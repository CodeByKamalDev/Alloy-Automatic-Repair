"""Independent verification (no Alloy / Kodkod / SAT solver involved).

A small, separate implementation of Alloy's relational semantics in pure Python:
  * its own parser for signatures, fields and the formula language used in the facts;
  * its own instance enumerator (all worlds up to a scope, or a random sample when
    there are too many);
  * its own evaluator (relations = sets of tuples).

It re-checks the bounded equivalence  "reference facts  <=>  repaired facts"
that equivalence.py asks Alloy to check, and reports for every plausible repair
whether the two tools agree.

Expected relation between the two verdicts (Alloy uses scope 4, this checker scope 3):
  * both 'equivalent' or both 'not equivalent'         -> agreement
  * Alloy 'not equivalent', checker 'equivalent'        -> allowed: the difference needs
                                                           4 atoms or was not sampled
  * Alloy 'equivalent', checker finds a counterexample  -> CONFLICT (must never happen,
                                                           every scope-3 world is a scope-4 world)
Output: results/independent/<dataset>_independent_check.json / .md
"""
import itertools
import json
import random
import re
from pathlib import Path

OUT = Path("results/independent")
EXHAUSTIVE_LIMIT = 200_000      # enumerate every world if there are at most this many
SAMPLES = 50_000                # otherwise check this many random worlds


class Unsupported(Exception):
    pass


# =============================================================================
# tokenizer + parser
# =============================================================================
_TOK = re.compile(r"""\s*(?:
    (?P<num>\d+)
  | (?P<op><=>|=>|=<|>=|<=|!=|->|<:|:>|\+\+|&&|\|\||!in\b|[-+&.~^*#=<>!|,:{}()\[\]@])
  | (?P<id>[A-Za-z_][\w'$]*(?:/[A-Za-z_][\w']*)?)
)""", re.X)


def strip_comments(t):
    t = re.sub(r"/\*.*?\*/", " ", t, flags=re.S)
    return re.sub(r"(//|--)[^\n]*", " ", t)


def tokenize(text):
    text = strip_comments(text)
    pos, out = 0, []
    while pos < len(text):
        if text[pos:].strip() == "":
            break
        m = _TOK.match(text, pos)
        if not m or m.end() == pos:
            raise Unsupported(f"cannot read near {text[pos:pos + 20]!r}")
        pos = m.end()
        out.append(m.group("num") or m.group("op") or m.group("id"))
    return out


QUANTS = {"all", "some", "no", "one", "lone"}


class Parser:
    def __init__(self, tokens):
        self.t, self.i = tokens, 0

    def peek(self, k=0):
        return self.t[self.i + k] if self.i + k < len(self.t) else None

    def take(self, want=None):
        tok = self.peek()
        if tok is None or (want is not None and tok != want):
            raise Unsupported(f"expected {want!r}, got {tok!r}")
        self.i += 1
        return tok

    def accept(self, *opts):
        if self.peek() in opts:
            return self.take()
        return None

    # ---- formulas (lowest precedence first) -----------------------------
    def block(self, end=None):
        fs = []
        while self.peek() is not None and self.peek() != end:
            fs.append(self.formula())
        return ("and", fs)

    def formula(self):
        q = self.peek()
        if q in QUANTS and self._is_decl_ahead():
            return self.quant()
        if q == "let":
            raise Unsupported("let")
        return self.f_or()

    def _is_decl_ahead(self):
        j = self.i + 1
        if self.t[j:j + 1] == ["disj"]:
            j += 1
        while j < len(self.t) and re.match(r"[A-Za-z_]", self.t[j] or "") and self.t[j] not in QUANTS:
            if j + 1 < len(self.t) and self.t[j + 1] == ":":
                return True
            if j + 1 < len(self.t) and self.t[j + 1] == ",":
                j += 2
                continue
            return False
        return False

    def quant(self):
        q = self.take()
        groups = []
        while True:
            disj = bool(self.accept("disj"))
            names = [self.take()]
            while self.accept(","):
                names.append(self.take())
            self.take(":")
            self.accept("one", "set", "some", "lone")
            bound = self.expr()
            groups.append((names, disj, bound))
            if self.accept(","):
                continue
            break
        if self.accept("|"):
            body = self.formula()
        else:
            self.take("{")
            body = self.block("}")
            self.take("}")
        return ("quant", q, groups, body)

    def f_or(self):
        a = self.f_iff()
        while self.accept("or", "||"):
            a = ("or", [a, self.f_iff()])
        return a

    def f_iff(self):
        a = self.f_implies()
        while self.accept("iff", "<=>"):
            a = ("iff", a, self.f_implies())
        return a

    def f_implies(self):
        a = self.f_and()
        if self.accept("implies", "=>"):
            b = self.f_implies()
            if self.accept("else"):
                return ("ite", a, b, self.f_implies())
            return ("implies", a, b)
        return a

    def f_and(self):
        a = self.f_not()
        while self.accept("and", "&&"):
            a = ("and", [a, self.f_not()])
        return a

    def f_not(self):
        if self.accept("not", "!"):
            return ("not", self.f_not())
        if self.peek() in QUANTS and self._is_decl_ahead():
            return self.quant()
        return self.f_cmp()

    def f_cmp(self):
        if self.peek() in ("no", "some", "one", "lone") and not self._is_decl_ahead():
            q = self.take()
            return ("mult", q, self.expr())
        if self.peek() == "(" :
            save = self.i
            try:
                self.take("(")
                f = self.formula()
                self.take(")")
                if self.peek() not in ("in", "=", "!=", "<", ">", "<=", "=<", ">=", "not", "!in",
                                       ".", "+", "-", "&", "->", "<:", ":>", "["):
                    return f
            except Unsupported:
                pass
            self.i = save
        if self.peek() == "{":
            self.take("{")
            f = self.block("}")
            self.take("}")
            return f
        a = self.expr()
        neg = False
        if self.peek() == "not" and self.peek(1) in ("in", "="):
            self.take()
            neg = True
        if self.peek() == "!" and self.peek(1) in ("in", "="):
            self.take()
            neg = True
        op = self.accept("in", "!in", "=", "!=", "<", ">", "<=", "=<", ">=")
        if op is None:
            if a[0] in ("pred_call",):
                return a
            raise Unsupported(f"expected a comparison after expression, got {self.peek()!r}")
        if op == "!in":
            op, neg = "in", not neg
        if op == "!=":
            op, neg = "=", not neg
        f = ("cmp", op, a, self.expr())
        return ("not", f) if neg else f

    # ---- expressions (lowest precedence first) -----------------------------
    def expr(self):
        if self.accept("#"):
            return ("card", self.e_union())
        return self.e_union()

    def e_union(self):
        a = self.e_override()
        while self.peek() in ("+", "-"):
            op = self.take()
            if self.accept("#"):
                b = ("card", self.e_override())
            else:
                b = self.e_override()
            a = ("union" if op == "+" else "diff", a, b)
        return a

    def e_override(self):
        a = self.e_inter()
        while self.accept("++"):
            a = ("override", a, self.e_inter())
        return a

    def e_inter(self):
        a = self.e_arrow()
        while self.accept("&"):
            a = ("inter", a, self.e_arrow())
        return a

    def e_arrow(self):
        a = self.e_restrict()
        while self.accept("->"):
            a = ("product", a, self.e_restrict())
        return a

    def e_restrict(self):
        a = self.e_join()
        while self.peek() in ("<:", ":>"):
            op = self.take()
            a = ("domres" if op == "<:" else "rngres", a, self.e_join())
        return a

    def e_join(self):
        a = self.e_unary()
        while True:
            if self.accept("."):
                a = ("join", a, self.e_unary())
            elif self.peek() == "[":
                self.take("[")
                arg = self.expr()
                self.take("]")
                a = ("join", arg, a)
            else:
                return a

    def e_unary(self):
        tok = self.peek()
        if tok in ("~", "^", "*"):
            self.take()
            return ({"~": "transpose", "^": "closure", "*": "rclosure"}[tok], self.e_unary())
        if tok == "(":
            self.take("(")
            e = self.expr()
            self.take(")")
            return e
        if tok is not None and tok.isdigit():
            self.take()
            return ("int", int(tok))
        if tok is not None and re.match(r"[A-Za-z_]", tok) and tok not in QUANTS | {
                "and", "or", "not", "implies", "iff", "else", "in", "disj", "let"}:
            self.take()
            return ("name", tok)
        raise Unsupported(f"unexpected token {tok!r}")


# =============================================================================
# model: signatures and fields
# =============================================================================
class Model:
    def __init__(self, base_text):
        self.sigs = {}        # name -> dict(abstract, mult, parent, subset_of, fields=[(fname, types, mult)])
        text = strip_comments(base_text)
        if re.search(r"\b(open|enum|var|pred|fun)\b", text):
            # predicates are fine only if no fact calls them; keep it simple and honest
            if re.search(r"\b(open|enum|var)\b", text):
                raise Unsupported("modules / enums / mutable signatures")
        for m in re.finditer(r"((?:abstract|one|lone|some)\s+)*sig\s+([\w\s,]+?)\s*"
                             r"(?:(extends|in)\s+([\w\s+]+?))?\s*\{([^}]*)\}", text):
            quals = re.findall(r"abstract|one|lone|some", m.group(0).split("sig")[0])
            names = [n.strip() for n in m.group(2).split(",")]
            for n in names:
                self.sigs[n] = dict(abstract="abstract" in quals,
                                    mult=next((q for q in quals if q != "abstract"), None),
                                    parent=m.group(4).strip() if m.group(3) == "extends" else None,
                                    subset_of=[x.strip() for x in m.group(4).split("+")]
                                    if m.group(3) == "in" else None,
                                    fields=self._fields(m.group(5)))

    @staticmethod
    def _fields(body):
        out = []
        for decl in [d for d in re.split(r",(?![^:]*->)", body) if d.strip()]:
            if ":" not in decl:
                continue
            names, typ = decl.split(":", 1)
            typ = typ.strip()
            mm = re.match(r"(set|one|lone|some|disj)\s+(.*)", typ)
            mult = mm.group(1) if mm else "one"
            typ = mm.group(2) if mm else typ
            parts = [re.sub(r"\b(set|one|lone|some)\b", "", p).strip() for p in typ.split("->")]
            if any(not re.fullmatch(r"\w+", p) for p in parts):
                raise Unsupported(f"field type {typ!r}")
            for n in names.split(","):
                out.append((n.strip(), parts, mult if len(parts) == 1 else "set"))
        return out

    def top_level(self):
        return [s for s, d in self.sigs.items() if d["parent"] is None and d["subset_of"] is None]

    def children(self, s):
        return [c for c, d in self.sigs.items() if d["parent"] == s]


# =============================================================================
# worlds
# =============================================================================
def _count_options(model, scope):
    """Per top-level sig: list of {leaf_sig: count} assignments."""
    def leaves(s):
        kids = model.children(s)
        own = [] if model.sigs[s]["abstract"] and kids else [s]
        return own + [l for k in kids for l in leaves(k)]

    opts = {}
    for top in model.top_level():
        lv = leaves(top)
        choices = []
        for counts in itertools.product(range(scope + 1), repeat=len(lv)):
            if sum(counts) > scope:
                continue
            ok = True
            for l, c in zip(lv, counts):
                m = model.sigs[l]["mult"]
                if (m == "one" and c != 1) or (m == "lone" and c > 1) or (m == "some" and c < 1):
                    ok = False
            # multiplicities of abstract / inner sigs
            for s in model.sigs:
                d = model.sigs[s]
                if d["mult"] and s not in lv and top in _ancestors(model, s) | {s}:
                    tot = sum(c for l, c in zip(lv, counts) if s in _ancestors(model, l) | {l})
                    if (d["mult"] == "one" and tot != 1) or (d["mult"] == "lone" and tot > 1) or \
                            (d["mult"] == "some" and tot < 1):
                        ok = False
            if ok:
                choices.append(dict(zip(lv, counts)))
        opts[top] = choices
    return opts


def _ancestors(model, s):
    out = set()
    while model.sigs[s]["parent"]:
        s = model.sigs[s]["parent"]
        out.add(s)
    return out


def _sig_sets(model, leaf_counts):
    atoms = {l: [f"{l}${i}" for i in range(c)] for l, c in leaf_counts.items()}
    sets = {}
    for s in model.sigs:
        if model.sigs[s]["subset_of"] is None:
            sets[s] = frozenset(a for l, xs in atoms.items() if s == l or s in _ancestors(model, l) for a in xs)
    return sets


def _field_choices(model, sets):
    """For every field: list of possible relation values (as frozensets of tuples)."""
    out = []
    for s, d in model.sigs.items():
        for fname, types, mult in d["fields"]:
            dom = sorted(sets.get(s, ()))
            rng = list(itertools.product(*[sorted(sets[t]) for t in types])) if all(t in sets for t in types) else None
            if rng is None:
                raise Unsupported(f"field {fname} over subset signature")
            per_atom = []
            for a in dom:
                subs = []
                for k in range(len(rng) + 1):
                    if (mult == "one" and k != 1) or (mult == "lone" and k > 1) or (mult == "some" and k < 1):
                        continue
                    subs += [frozenset((a,) + t for t in c) for c in itertools.combinations(rng, k)]
                per_atom.append(subs)
            out.append((f"{s}.{fname}", fname, per_atom))
    return out


def _subset_choices(model, sets):
    out = []
    for s, d in model.sigs.items():
        if d["subset_of"]:
            pool = sorted(set().union(*[sets[p] for p in d["subset_of"]]))
            m = d["mult"]
            opts = [frozenset(c) for k in range(len(pool) + 1) for c in itertools.combinations(pool, k)
                    if not ((m == "one" and k != 1) or (m == "lone" and k > 1) or (m == "some" and k < 1))]
            out.append((s, opts))
    return out


def worlds(model, scope, rng, limit=EXHAUSTIVE_LIMIT, samples=SAMPLES):
    """Yield worlds {name: relation}. Returns ('exhaustive'|'sampled', total) via .info."""
    tops = _count_options(model, scope)
    combos = list(itertools.product(*tops.values()))
    plans, total = [], 0
    for combo in combos:
        leaf_counts = {}
        for d in combo:
            leaf_counts.update(d)
        sets = _sig_sets(model, leaf_counts)
        sub = _subset_choices(model, sets)
        flds = _field_choices(model, sets)
        n = 1
        for _, o in sub:
            n *= len(o)
        for _, _, per in flds:
            for p in per:
                n *= len(p)
        plans.append((sets, sub, flds, n))
        total += n
    worlds.info = ("exhaustive", total) if total <= limit else ("sampled", samples)

    def build(sets, sub, sub_vals, fld_pick, flds):
        w = dict(sets)
        for (name, _), v in zip(sub, sub_vals):
            w[name] = v
        for (_, fname, _), parts in zip(flds, fld_pick):
            r = frozenset().union(*parts) if parts else frozenset()
            w[fname] = w.get(fname, frozenset()) | r
        return w

    if total <= limit:
        for sets, sub, flds, _ in plans:
            for sv in itertools.product(*[o for _, o in sub]):
                for fp in itertools.product(*[itertools.product(*per) for _, _, per in flds]):
                    yield build(sets, sub, sv, fp, flds)
    else:
        weights = [p[3] for p in plans]
        for _ in range(samples):
            sets, sub, flds, _ = rng.choices(plans, weights=weights)[0]
            sv = tuple(rng.choice(o) for _, o in sub)
            fp = [tuple(rng.choice(p) for p in per) for _, _, per in flds]
            yield build(sets, sub, sv, fp, flds)


# =============================================================================
# evaluator
# =============================================================================
def _join(a, b):
    return frozenset(x[:-1] + y[1:] for x in a for y in b if x[-1] == y[0])


def _closure(r):
    res = set(r)
    while True:
        new = {(a, d) for (a, b) in res for (c, d) in res if b == c} - res
        if not new:
            return frozenset(res)
        res |= new


class Evaluator:
    def __init__(self, world):
        self.w = world
        atoms = set()
        for v in world.values():
            for t in v:
                atoms.update((t,) if isinstance(t, str) else t)
        self.univ = frozenset((a,) for a in atoms)

    def rel(self, name, env):
        if name in env:
            return env[name]
        if name == "univ":
            return self.univ
        if name == "none":
            return frozenset()
        if name == "iden":
            return frozenset((a[0], a[0]) for a in self.univ)
        if name in self.w:
            v = self.w[name]
            return frozenset((x,) if isinstance(x, str) else x for x in v)
        raise Unsupported(f"unknown name {name}")

    def e(self, n, env):
        k = n[0]
        if k == "name":
            return self.rel(n[1], env)
        if k == "int":
            return n[1]
        if k == "card":
            return len(self.e(n[1], env))
        a = self.e(n[1], env)
        if k == "transpose":
            return frozenset(t[::-1] for t in a)
        if k == "closure":
            return _closure(a)
        if k == "rclosure":
            return _closure(a) | frozenset((x[0], x[0]) for x in self.univ)
        b = self.e(n[2], env)
        if isinstance(a, int) or isinstance(b, int):
            if k == "union":
                return a + b
            if k == "diff":
                return a - b
            raise Unsupported("integer operator")
        return {"union": lambda: a | b, "diff": lambda: a - b, "inter": lambda: a & b,
                "join": lambda: _join(a, b),
                "product": lambda: frozenset(x + y for x in a for y in b),
                "override": lambda: frozenset(t for t in a if t[0] not in {u[0] for u in b}) | b,
                "domres": lambda: frozenset(t for t in b if (t[0],) in a),
                "rngres": lambda: frozenset(t for t in a if (t[-1],) in b)}[k]()

    def f(self, n, env):
        k = n[0]
        if k == "and":
            return all(self.f(x, env) for x in n[1])
        if k == "or":
            return any(self.f(x, env) for x in n[1])
        if k == "not":
            return not self.f(n[1], env)
        if k == "implies":
            return (not self.f(n[1], env)) or self.f(n[2], env)
        if k == "iff":
            return self.f(n[1], env) == self.f(n[2], env)
        if k == "ite":
            return self.f(n[2], env) if self.f(n[1], env) else self.f(n[3], env)
        if k == "mult":
            c = len(self.e(n[2], env))
            return {"no": c == 0, "some": c > 0, "one": c == 1, "lone": c <= 1}[n[1]]
        if k == "cmp":
            op, a, b = n[1], self.e(n[2], env), self.e(n[3], env)
            if isinstance(a, int) or isinstance(b, int):
                if not (isinstance(a, int) and isinstance(b, int)):
                    raise Unsupported("int/set comparison")
                return {"=": a == b, "<": a < b, ">": a > b, "<=": a <= b, "=<": a <= b, ">=": a >= b}[op]
            if op == "in":
                return a <= b
            if op == "=":
                return a == b
            raise Unsupported(f"comparison {op} on sets")
        if k == "quant":
            return self.quant(n[1], n[2], n[3], env)
        raise Unsupported(f"formula {k}")

    def quant(self, q, groups, body, env):
        vars_ = []
        for names, disj, bound in groups:
            dom = sorted(self.e(bound, env))
            if any(len(t) != 1 for t in dom):
                raise Unsupported("quantifier over a non-unary bound")
            vars_.append((names, disj, dom))
        cnt = 0
        for assign in self._assignments(vars_):
            e2 = dict(env)
            e2.update(assign)
            if self.f(body, e2):
                cnt += 1
                if q in ("some",):
                    return True
                if q == "no":
                    return False
                if q in ("one", "lone") and cnt > 1:
                    return False
            elif q == "all":
                return False
        return {"all": True, "some": False, "no": True, "one": cnt == 1, "lone": cnt <= 1}[q]

    def _assignments(self, vars_):
        if not vars_:
            yield {}
            return
        (names, disj, dom), rest = vars_[0], vars_[1:]
        for combo in itertools.product(dom, repeat=len(names)):
            if disj and len(set(combo)) < len(combo):
                continue
            here = {n: frozenset([t]) for n, t in zip(names, combo)}
            for more in self._assignments(rest):
                d = dict(here)
                d.update(more)
                yield d


def parse_facts(bodies):
    return [Parser(tokenize(b)).block() for b in bodies]


def equivalent(base, ref_bodies, cand_bodies, scope=3, seed=0):
    """-> dict(verdict='equivalent'|'not-equivalent'|'unsupported', mode, worlds, counterexample)."""
    try:
        model = Model(base)
        ref, cand = parse_facts(ref_bodies), parse_facts(cand_bodies)
        rng = random.Random(seed)
        n = 0
        gen = worlds(model, scope, rng)
        for w in gen:
            n += 1
            ev = Evaluator(w)
            if all(ev.f(x, {}) for x in ref) != all(ev.f(x, {}) for x in cand):
                return dict(verdict="not-equivalent", mode=worlds.info[0], worlds=n,
                            counterexample={k: sorted(map(str, v)) for k, v in w.items()})
        return dict(verdict="equivalent", mode=worlds.info[0], worlds=n)
    except (Unsupported, RecursionError, KeyError, IndexError) as e:
        return dict(verdict="unsupported", reason=str(e)[:120])


# =============================================================================
# driver over the experiment results
# =============================================================================
def check_all(dataset="handwritten", seeds=(None,)):
    from . import dataset as ds
    from .alloy_utils import split_facts
    from .main import BUDGET, raw_path
    from .repair import repair
    rows = []
    for s in seeds:
        p = raw_path(s, dataset)
        if not p.exists():
            print(f"!! missing {p}")
            continue
        for r in json.loads(p.read_text(encoding="utf-8")):
            if not r.get("plausible") or r.get("equivalent") is None:
                continue
            spec, tests = ds.load_model(r["model"])
            base, ref_facts = split_facts(spec)
            fdir = ds.faults_dir(r["model"], s)
            _, faulty = split_facts((fdir / f"{r['fault']}.als").read_text(encoding="utf-8"))
            if r.get("external"):    # ARepair / BeAFix: repaired facts stored in the record
                out = dict(facts=[tuple(x) for x in r["repaired_facts"]])
            else:
                out = repair(base, faulty, tests, r["method"], budget=BUDGET, seed=1 if s in (None, 7) else s)
            res = equivalent(base, [b for _, b in ref_facts], [b for _, b in out["facts"]])
            alloy = "equivalent" if r["equivalent"] else "not-equivalent"
            if res["verdict"] == "unsupported":
                agree = "unsupported"
            elif res["verdict"] == alloy:
                agree = "agree"
            elif alloy == "equivalent":
                agree = "CONFLICT"
            else:
                agree = "needs-larger-scope"
            rows.append(dict(seed=s if s is not None else 7, model=r["model"], fault=r["fault"],
                             method=r["method"], alloy_scope4=alloy, independent_scope3=res["verdict"],
                             mode=res.get("mode"), worlds=res.get("worlds"), result=agree,
                             reason=res.get("reason")))
            print(f"{r['model']:15s} {r['fault']} {r['method']:9s} Alloy={alloy:15s} "
                  f"independent={res['verdict']:15s} ({res.get('mode', '-')}, {res.get('worlds', '-')} worlds) -> {agree}",
                  flush=True)
    from collections import Counter
    c = Counter(r["result"] for r in rows)
    summary = dict(dataset=dataset, checked=len(rows), **{k: c.get(k, 0) for k in
                   ("agree", "needs-larger-scope", "CONFLICT", "unsupported")})
    supported = len(rows) - summary["unsupported"]
    summary["agreement_%_of_supported"] = round(100 * summary["agree"] / supported, 1) if supported else None
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{dataset}_independent_check.json").write_text(
        json.dumps(dict(summary=summary, rows=rows), indent=2, ensure_ascii=False), encoding="utf-8")
    md = ["# Independent verification of bounded equivalence\n",
          "Alloy (scope 4) vs. an independent Python evaluator (scope 3, no SAT solver).\n",
          "| Measure | Value |", "|---|---|"] + [f"| {k} | {v} |" for k, v in summary.items()]
    md += ["\n| Model | Fault | Method | Alloy | Independent | Mode | Worlds | Result |",
           "|---|---|---|---|---|---|---:|---|"]
    md += [f"| {r['model']} | {r['fault']} | {r['method']} | {r['alloy_scope4']} | {r['independent_scope3']} | "
           f"{r['mode'] or '-'} | {r['worlds'] or '-'} | {r['result']} |" for r in rows]
    (OUT / f"{dataset}_independent_check.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n" + "\n".join(md[:4 + len(summary)]))
    if summary["CONFLICT"]:
        print("!! CONFLICT rows found: one of the two tools is wrong — inspect them")
    return summary
