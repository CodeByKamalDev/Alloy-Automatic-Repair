"""Run the full experiment: faults -> 4 repair methods -> held-out + equivalence check -> metrics -> charts.
Usage: python -m src.main --prepare | --run [--max-seconds N] | --report"""
import argparse, json, time
from pathlib import Path
from .alloy_utils import split_facts, render
from .dataset import MODELS_DIR, load_model, make_faults
from .equivalence import equivalent
from .evaluation import aggregate, save_report
from .plot_results import generate_charts
from .repair import METHODS, repair
from .validator import evaluate, save_cache

RAW = Path("results/raw/results_v2.json")
BUDGET = 40


def models():
    return sorted(p.name for p in MODELS_DIR.iterdir() if (p / "spec.als").exists())


def prepare():
    for m in models():
        if not (MODELS_DIR / m / "faults" / "index.json").exists():
            idx = make_faults(m)
            print(m, "->", len(idx), "faults")
    save_cache()


def run(max_seconds):
    t0 = time.time()
    records = json.loads(RAW.read_text()) if RAW.exists() else []
    done = {(r["model"], r["fault"], r["method"]) for r in records}
    for m in models():
        spec, tests = load_model(m)
        base, _ = split_facts(spec)
        for f in json.loads((MODELS_DIR / m / "faults" / "index.json").read_text()):
            if all((m, f["id"], meth) in done for meth in METHODS):
                continue
            if time.time() - t0 > max_seconds:
                print("time limit reached - rerun to continue"); return False
            ftext = (MODELS_DIR / m / "faults" / f"{f['id']}.als").read_text()
            _, ffacts = split_facts(ftext)
            for meth in METHODS:
                if (m, f["id"], meth) in done:
                    continue
                r = repair(base, ffacts, tests, meth, budget=BUDGET, seed=1)
                rec = dict(model=m, fault=f["id"], order=f["order"], method=meth, plausible=r["plausible"],
                           candidates=r["candidates"], seconds=round(r["seconds"], 3), edit_size=len(r["edits"]),
                           edits=r["edits"], held_pass=None, equivalent=None, correct=False, overfit=False)
                if r["plausible"]:
                    rtext = render(base, r["facts"])
                    ev = evaluate(rtext, tests)

                    if ev is not None:
                        rec["seen_pass"] = bool(ev[0] == ev[1])
                        rec["held_pass"] = bool(ev[2] == ev[3])

                        eq = equivalent(spec, rtext, scope=4)
                        rec["equivalent"] = eq

                        # Overfitting means passing seen tests but failing held-out tests.
                        rec["overfit"] = bool(
                            rec["seen_pass"] and not rec["held_pass"]
                        )

                        # Correct repair requires all tests and bounded equivalence.
                        rec["correct"] = bool(
                            rec["seen_pass"]
                            and rec["held_pass"]
                            and eq is True
                        )

                        if eq is None:
                            rec["equivalence_error"] = True

                    else:
                        rec["validation_error"] = True
                        rec["seen_pass"] = None
                        rec["held_pass"] = None
                records.append(rec)
                print(m, f["id"], meth, "plausible" if r["plausible"] else "FAIL", "correct" if rec["correct"] else "",
                      r["candidates"], flush=True)
            RAW.parent.mkdir(parents=True, exist_ok=True)
            RAW.write_text(json.dumps(records, indent=1, ensure_ascii=False), encoding="utf-8")
            save_cache()
    return True


def report():
    records = json.loads(RAW.read_text())
    rep = aggregate(records)
    save_report(rep)
    generate_charts(rep)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--prepare", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--max-seconds", type=int, default=240)
    a = ap.parse_args()
    if a.prepare: prepare()
    if a.run and run(a.max_seconds): report()
    if a.report: report()
