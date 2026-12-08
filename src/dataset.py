"""Fault injection: single-edit and double-edit faulty specs, kept only if seen tests detect them."""
import json, random
from pathlib import Path
from .alloy_utils import split_facts, render
from .mutation import token_edits, drop_edits
from .repair import seen_only
from .validator import run_alloy, verdicts

MODELS_DIR = Path("models")


def load_model(name):
    d = MODELS_DIR / name
    return (d / "spec.als").read_text(), (d / "tests.als").read_text()


def _detected(base, facts, tests_seen):
    res, _ = run_alloy(render(base, facts) + "\n" + tests_seen)
    return res is not None and not all(verdicts(res).values())


def faults_dir(name, seed=None):
    """Original fault set (seed 7) lives in faults/; extra runs use faults_s<seed>/.
    Real-data models (Alloy4Fun) have one fixed fault set: the student's submission."""
    if MODELS_DIR.name != "models":
        return MODELS_DIR / name / "faults"
    return MODELS_DIR / name / ("faults" if seed in (None, 7) else f"faults_s{seed}")


def make_faults(name, n_single=3, n_double=1, seed=7):
    spec, tests = load_model(name)
    base, facts = split_facts(spec)
    ts, rng = seen_only(tests), random.Random(seed)
    ref_text = render(base, facts)
    singles = list(token_edits(facts, range(len(facts)))) + list(drop_edits(facts, range(len(facts))))
    rng.shuffle(singles)
    out, seen_text = [], {ref_text}
    for f, desc in singles:
        if len([o for o in out if o["order"] == 1]) >= n_single:
            break
        t = render(base, f)
        if t not in seen_text and _detected(base, f, ts):
            seen_text.add(t); out.append(dict(order=1, edits=[desc], facts=f))
    tries = 0
    while len([o for o in out if o["order"] == 2]) < n_double and tries < 40:
        tries += 1
        f1, d1 = rng.choice(singles)
        second = list(token_edits(f1, range(len(f1)))) + list(drop_edits(f1, range(len(f1))))
        if not second:
            continue
        f2, d2 = rng.choice(second)
        t = render(base, f2)
        if t not in seen_text and _detected(base, f2, ts):
            seen_text.add(t); out.append(dict(order=2, edits=[d1, d2], facts=f2))
    d = faults_dir(name, seed)
    d.mkdir(exist_ok=True)
    index = []
    for k, o in enumerate(out, 1):
        fid = f"F{k:02d}"
        (d / f"{fid}.als").write_text(render(base, o["facts"]), encoding="utf-8")
        index.append(dict(id=fid, order=o["order"], injected=o["edits"]))
    (d / "index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")
    return index
