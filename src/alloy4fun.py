"""Real data: faulty student specifications from Alloy4Fun.

Source: the Alloy4Fun repair benchmark (1,935 faulty student submissions, 6 problems,
each paired with the instructor's reference predicate), as packaged by the
AlloySpecRepair project (github.com/Mohannadcse/AlloySpecRepair, MIT license,
fixed commit below for reproducibility).

Every selected submission is converted into this project's format, so the SAME
repair pipeline runs on it unchanged:

  models_a4f/<id>/spec.als        reference: model + `fact <pred> { reference body }`
  models_a4f/<id>/faults/F01.als  faulty:    model + `fact <pred> { student's body }`
  models_a4f/<id>/tests.als       seen_* / held_* commands generated from the reference
  models_a4f/<id>/meta.json       source file, predicate, bodies

Making the student's predicate a fact turns "is the predicate true in world W?" into
"is world W allowed by the facts?", which is exactly what this project's run/check
commands test:
  expected TRUE  ->  label: run  tK for 3          (passes iff W is allowed)
  expected FALSE ->  label: check NotK for 3       (assert NotK { not tK }; passes iff W is not allowed)
Each test pred tK pins one small world exactly. Worlds come from Alloy:
  pos  : the reference is true      neg : the reference is false
  diff : student and reference disagree (exposes the fault)
Seen = 1 diff + 2 pos + 2 neg ; held-out = the rest. Every test is validated on the
reference (must pass) and the faulty spec; submissions the seen tests cannot detect,
that do not compile, or that equal the reference at scope 3 are dropped.

  python -m src.main --get-a4f [--a4f-per-problem 5]
  python -m src.main --dataset a4f --run --max-seconds 3600
"""
import io
import json
import random
import re
import shutil
import subprocess
import tarfile
import tempfile
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

from .validator import run_alloy, verdicts, save_cache

REPO = "Mohannadcse/AlloySpecRepair"
COMMIT = "4117c56ae24bc10fa68ef31600b24c73bdcb6e4d"
BENCH = Path("data/a4f")
OUT = Path("models_a4f")
ORACLE_MARK = "/*======== IFF PERFECT ORACLE"
TARGET_RE = re.compile(r"repair_pred_1\s*\{\s*(\w+)\s*\[\s*\]\s*iff\s*(\w+)\s*\[\s*\]")
SCOPE = 3
REPEAT = 4
N_SEEN = {"diff": 1, "pos": 2, "neg": 2}


# ---------------------------------------------------------------------------
# download
# ---------------------------------------------------------------------------
def download():
    if BENCH.exists() and sum(1 for _ in BENCH.rglob("*.als")) > 1000:
        return
    tmp = Path(tempfile.mkdtemp())
    try:
        try:
            url = f"https://codeload.github.com/{REPO}/tar.gz/{COMMIT}"
            data = urllib.request.urlopen(url, timeout=120).read()
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as t:
                members = [m for m in t.getmembers() if "/datasets/a4f/" in m.name and m.isfile()]
                for m in members:
                    dst = BENCH / m.name.split("/datasets/a4f/", 1)[1]
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    dst.write_bytes(t.extractfile(m).read())
        except Exception as e:  # noqa: BLE001
            print(f"== direct download failed ({e}); using git ...")
            repo = tmp / "repo"
            subprocess.run(["git", "clone", "-q", "--filter=blob:none", "--no-checkout",
                            f"https://github.com/{REPO}.git", str(repo)], check=True)
            subprocess.run(["git", "-C", str(repo), "sparse-checkout", "set", "--no-cone", "datasets/a4f"], check=True)
            subprocess.run(["git", "-C", str(repo), "checkout", "-q", COMMIT], check=True)
            if BENCH.exists():
                shutil.rmtree(BENCH)
            shutil.copytree(repo / "datasets" / "a4f", BENCH)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"== benchmark: {sum(1 for _ in BENCH.rglob('*.als'))} faulty specs in {BENCH}")


# ---------------------------------------------------------------------------
# Alloy text helpers
# ---------------------------------------------------------------------------
def strip_comments(t):
    t = re.sub(r"/\*.*?\*/", " ", t, flags=re.S)
    return re.sub(r"(//|--)[^\n]*", "", t)


def _match_brace(text, i):
    depth = 0
    for j in range(i, len(text)):
        depth += {"{": 1, "}": -1}.get(text[j], 0)
        if depth == 0:
            return j
    raise ValueError("unbalanced braces")


def find_pred(text, name):
    m = re.search(rf"\bpred\s+{re.escape(name)}\s*(\[[^\]]*\])?\s*\{{", text)
    if not m:
        return None
    end = _match_brace(text, m.end() - 1)
    return m.start(), m.end(), end, (m.group(1) or "").strip("[] ")


# ---------------------------------------------------------------------------
# instances -> exact test predicates
# ---------------------------------------------------------------------------
def parse_instance(text):
    inst = {"sigs": {}, "fields": {}, "module": {}}
    builtin = {"univ", "Int", "seq/Int", "String", "none"}
    for line in text.splitlines():
        key, eq, val = line.partition("=")
        key, val = key.strip(), val.strip()
        if not eq or not (val.startswith("{") and val.endswith("}")) or key in builtin or key.startswith("skolem"):
            continue
        items = [x.strip() for x in val[1:-1].split(",") if x.strip()]
        if key.startswith("this/"):
            name = key[5:]
            (inst["fields"] if "<:" in name else inst["sigs"])[name] = (
                [t.split("->") for t in items] if "<:" in name else items)
        else:
            inst["module"][key] = [t.split("->") for t in items]
    return inst


def instance_to_pred(inst, name):
    atoms = sorted({a for xs in inst["sigs"].values() for a in xs})
    var = {a: f"tAtom{i}" for i, a in enumerate(atoms)}
    plus = lambda xs: " + ".join(xs)
    conj = [f"{s} = {plus([var[a] for a in xs])}" if xs else f"no {s}" for s, xs in sorted(inst["sigs"].items())]
    for fld, tuples in sorted(inst["fields"].items()):
        if any(a not in var for t in tuples for a in t):
            return None
        terms = ["->".join(var[a] for a in t) for t in tuples]
        conj.append(f"{fld} = {plus(terms)}" if terms else f"no {fld}")
    groups = defaultdict(dict)
    for key, tuples in inst["module"].items():
        alias, rel = key.split("/", 1)
        groups[alias][rel] = tuples
    for alias, rels in groups.items():          # util/ordering (problem 'production')
        if set(rels) != {"Ord", "Ord<:First", "Ord<:Next"}:
            return None
        first = [t[1] for t in rels["Ord<:First"]]
        nxt = [t[1:] for t in rels["Ord<:Next"]]
        if any(a not in var for a in first) or any(a not in var for t in nxt for a in t):
            return None
        conj.append(f"{alias}/first = {plus([var[a] for a in first])}" if first else f"no {alias}/first")
        conj.append(f"{alias}/next = {plus([var[a] + '->' + var[b] for a, b in nxt])}" if nxt else f"no {alias}/next")
    body = " and ".join(conj) if conj else "some univ"
    if atoms:
        by_sig = defaultdict(list)
        for a in atoms:
            by_sig[a.rsplit("$", 1)[0]].append(var[a])
        decls = ", ".join(("disj " if len(v) > 1 else "") + ", ".join(v) + " : " + s for s, v in sorted(by_sig.items()))
        body = f"some {decls} | {body}"
    return f"pred {name} {{ {body} }}"


def alloy_instances(text, repeat):
    """Run every command of `text`, return {command: [instance, ...]} (text output)."""
    import os
    from .validator import ALLOY_JAR, JAVA_FLAGS
    tmp = Path(tempfile.mkdtemp())
    try:
        src = tmp / "g.als"
        src.write_text(text, encoding="utf-8")
        p = subprocess.run(["java", *JAVA_FLAGS, "-jar", str(ALLOY_JAR), "exec", "-f", "-r", str(repeat),
                            "-t", "text", "-o", str(tmp / "out"), str(src)],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
        out = {}
        for f in sorted((tmp / "out").glob("*-solution-*.txt")) if (tmp / "out").exists() else []:
            out.setdefault(f.name.rsplit("-solution-", 1)[0], []).append(
                parse_instance(f.read_text(encoding="utf-8", errors="replace")))
        return out
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------------------
# conversion
# ---------------------------------------------------------------------------
def load_benchmark():
    samples = []
    for f in sorted(BENCH.rglob("*.als")):
        text = f.read_text(encoding="utf-8", errors="replace")
        if ORACLE_MARK not in text:
            continue
        spec, oracle = text.split(ORACLE_MARK, 1)
        m = TARGET_RE.search(oracle)
        if not m:
            continue
        spec, oracle = strip_comments(spec), strip_comments(oracle)
        target, ref = m.group(1), m.group(2)
        hit, rhit = find_pred(spec, target), find_pred(oracle, ref)
        if not hit or not rhit or hit[3] or rhit[3]:
            continue
        base = (spec[:hit[0]] + spec[hit[2] + 1:]).strip() + "\n"
        if re.search(rf"\b{re.escape(target)}\b", base):
            continue                                   # other code calls the predicate
        samples.append(dict(id=f.stem, problem=f.relative_to(BENCH).parts[0], source=str(f.relative_to(BENCH)),
                            target=target, base=base,
                            faulty=" ".join(spec[hit[1]:hit[2]].split()),
                            reference=" ".join(oracle[rhit[1]:rhit[2]].split())))
    return samples


def select(samples, per_problem, seed=0):
    rng = random.Random(seed)
    by = defaultdict(lambda: defaultdict(list))
    for s in samples:
        by[s["problem"]][s["target"]].append(s)
    chosen = []
    for p in sorted(by):
        groups = [g[:] for _, g in sorted(by[p].items())]
        for g in groups:
            rng.shuffle(g)
        picked, i = [], 0
        while len(picked) < per_problem and any(groups):
            g = groups[i % len(groups)]
            if g:
                picked.append(g.pop())
            i += 1
        chosen += picked
    return chosen


def with_fact(base, name, body):
    return base + f"\nfact {name} {{\n  {body}\n}}\n"


def convert(s, seed=0):
    rng = random.Random(f"{seed}-{s['id']}")
    T = s["target"]
    gen = (s["base"] + f"\npred aRef {{ {s['reference']} }}\npred aFlt {{ {s['faulty']} }}\n"
           f"check aEquiv {{ aRef iff aFlt }} for {SCOPE}\n"
           f"run aPos {{ aRef }} for {SCOPE}\nrun aNeg {{ not aRef }} for {SCOPE}\n"
           f"run aDiff {{ not (aRef iff aFlt) }} for {SCOPE}\n")
    inst = alloy_instances(gen, REPEAT)
    if not inst:
        return "does-not-compile", None
    if "aEquiv" not in inst:
        return "equivalent-to-reference", None
    tests, bodies = [], set()
    for kind, cmd in (("diff", "aDiff"), ("pos", "aPos"), ("neg", "aNeg")):
        for w in inst.get(cmd, []):
            pred = instance_to_pred(w, f"t{len(tests)}")
            if pred is None or pred.split("{", 1)[1] in bodies:
                continue
            bodies.add(pred.split("{", 1)[1])
            tests.append(dict(name=f"t{len(tests)}", kind=kind, pred=pred))
    if not tests:
        return "no-tests", None
    ref_spec = with_fact(s["base"], T, s["reference"])
    flt_spec = with_fact(s["base"], T, s["faulty"])

    def commands(label_of):
        lines = []
        for t in tests:
            lines.append(t["pred"])
            lines.append(f"assert Not_{t['name']} {{ not {t['name']} }}")
        for t in tests:
            lab = label_of(t)
            lines.append(f"{lab}: run {t['name']} for {SCOPE}" if t["expected"]
                         else f"{lab}: check Not_{t['name']} for {SCOPE}")
        return "\n".join(lines) + "\n"

    # expected value = the reference: a world is expected-allowed iff aRef holds in it
    for t in tests:
        t["expected"] = t["kind"] != "neg"
    probe = commands(lambda t: f"c_{t['name']}")
    # for diff worlds the reference may be TRUE or FALSE: find out on the reference spec
    res_ref, _ = run_alloy(ref_spec + "\n" + probe)
    if res_ref is None:
        return "tests-do-not-compile", None
    v = verdicts(res_ref)
    for t in tests:
        if t["kind"] == "diff" and not v[f"c_{t['name']}"]:
            t["expected"] = False                       # reference is false in this world
    probe = commands(lambda t: f"c_{t['name']}")
    v_ref = verdicts(run_alloy(ref_spec + "\n" + probe)[0])
    res_flt, _ = run_alloy(flt_spec + "\n" + probe)
    if res_flt is None:
        return "faulty-does-not-compile", None
    v_flt = verdicts(res_flt)
    valid = [t for t in tests if v_ref[f"c_{t['name']}"]]
    for t in valid:
        t["passes_faulty"] = v_flt[f"c_{t['name']}"]
    valid = [t for t in valid if not (t["kind"] == "diff" and t["passes_faulty"])]
    by_kind = defaultdict(list)
    for t in valid:
        by_kind[t["kind"]].append(t)
    for kind, ts in by_kind.items():
        rng.shuffle(ts)
        for i, t in enumerate(ts):
            t["split"] = "seen" if i < N_SEEN.get(kind, 0) else "held"
    if not any(t["split"] == "seen" and not t["passes_faulty"] for t in valid):
        return "not-detected-by-seen-tests", None
    if not any(t["split"] == "held" for t in valid):
        return "no-held-out-tests", None
    valid.sort(key=lambda t: (t["split"] != "seen", t["name"]))
    tests[:] = valid
    tests_text = commands(lambda t: f"{t['split']}_{t['name']}")
    return "ok", dict(ref_spec=ref_spec, flt_spec=flt_spec, tests=tests_text,
                      meta=dict(id=s["id"], problem=s["problem"], source=s["source"], predicate=T,
                                faulty_body=s["faulty"], reference_body=s["reference"],
                                tests=[{k: t[k] for k in ("name", "kind", "expected", "split", "passes_faulty")}
                                       for t in valid]))


def build_a4f_models(per_problem=5, seed=0):
    download()
    allsamples = load_benchmark()
    chosen = select(allsamples, per_problem, seed)
    print(f"== {len(allsamples)} usable submissions; converting {len(chosen)} ({per_problem} per problem) ...")
    status = Counter()
    OUT.mkdir(exist_ok=True)
    for i, s in enumerate(chosen, 1):
        d = OUT / s["id"]
        if (d / "spec.als").exists():
            status["ok (already converted)"] += 1
            continue
        st, out = convert(s, seed)
        status[st] += 1
        print(f"  [{i}/{len(chosen)}] {s['id']}: {st}", flush=True)
        if st != "ok":
            continue
        (d / "faults").mkdir(parents=True, exist_ok=True)
        (d / "spec.als").write_text(out["ref_spec"], encoding="utf-8")
        (d / "tests.als").write_text(out["tests"], encoding="utf-8")
        (d / "faults" / "F01.als").write_text(out["flt_spec"], encoding="utf-8")
        (d / "faults" / "index.json").write_text(json.dumps(
            [dict(id="F01", order=1, injected=[f"Alloy4Fun student submission ({s['source']})"])],
            indent=2, ensure_ascii=False), encoding="utf-8")
        (d / "meta.json").write_text(json.dumps(out["meta"], indent=2, ensure_ascii=False), encoding="utf-8")
    save_cache()
    print("== conversion:", dict(status))
    print(f"== {sum(1 for p in OUT.iterdir() if (p / 'spec.als').exists())} models in {OUT}/  ->  "
          "python -m src.main --dataset a4f --run")
