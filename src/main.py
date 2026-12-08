"""Run the full experiment: faults -> 4 repair methods -> held-out + equivalence check -> metrics -> charts.

Usage (original single run, unchanged):
  python -m src.main --prepare | --run [--max-seconds N] | --report

Multiple runs + statistics:
  python -m src.main --prepare --run --seeds 7 11 13 17 19 --max-seconds 3600
  python -m src.main --stats --seeds 7 11 13 17 19

Real data (Alloy4Fun) instead of the hand-written models:
  python -m src.main --dataset a4f ...        (see src/alloy4fun.py: --get-a4f first)

External baselines (ARepair, BeAFix):
  bash baselines/setup_baselines.sh
  python -m src.main --dataset a4f --external-baselines

Manual review (RQ5) and independent verification:
  python -m src.main --review-sheet --reviewers 1
  python -m src.main --single-review results/review/review_sheet.csv
  python -m src.main --reviewers 2 --review-sheet  # optional two-reviewer workflow
  python -m src.main --kappa results/review/review_sheet.csv  # two reviewers only
  python -m src.main --independent-check
"""
import argparse, json, time
from pathlib import Path
from . import dataset as ds
from .alloy_utils import split_facts, render
from .equivalence import equivalent
from .evaluation import aggregate, save_report
from .plot_results import generate_charts
from .repair import METHODS, repair
from .validator import evaluate, save_cache

RAW = Path("results/raw/results_v2.json")
BUDGET = 40
DATASETS = {"handwritten": Path("models"), "a4f": Path("models_a4f")}


def raw_path(seed=None, dataset="handwritten"):
    """Original run keeps its file; every extra seed / dataset gets its own file."""
    if dataset == "handwritten" and seed in (None, 7):
        return RAW
    prefix = "" if dataset == "handwritten" else f"{dataset}_"
    return Path(f"results/raw/{prefix}results_seed{seed if seed is not None else 7}.json")


def models():
    return sorted(p.name for p in ds.MODELS_DIR.iterdir() if (p / "spec.als").exists())


def prepare(seed=None):
    for m in models():
        if not (ds.faults_dir(m, seed) / "index.json").exists():
            idx = ds.make_faults(m, seed=7 if seed is None else seed)
            print(m, "->", len(idx), "faults", f"(seed {seed})" if seed is not None else "")
    save_cache()


def run(max_seconds, seed=None, dataset="handwritten"):
    t0 = time.time()
    raw = raw_path(seed, dataset)
    records = json.loads(raw.read_text(encoding="utf-8")) if raw.exists() else []
    done = {(r["model"], r["fault"], r["method"]) for r in records}
    search_seed = 1 if seed in (None, 7) else seed
    for m in models():
        spec, tests = ds.load_model(m)
        base, _ = split_facts(spec)
        fdir = ds.faults_dir(m, seed)
        if not (fdir / "index.json").exists():
            continue
        for f in json.loads((fdir / "index.json").read_text(encoding="utf-8")):
            if all((m, f["id"], meth) in done for meth in METHODS):
                continue
            if time.time() - t0 > max_seconds:
                print("time limit reached - rerun to continue"); return False
            ftext = (fdir / f"{f['id']}.als").read_text(encoding="utf-8")
            _, ffacts = split_facts(ftext)
            for meth in METHODS:
                if (m, f["id"], meth) in done:
                    continue
                r = repair(base, ffacts, tests, meth, budget=BUDGET, seed=search_seed)
                rec = dict(model=m, fault=f["id"], order=f["order"], method=meth, plausible=r["plausible"],
                           candidates=r["candidates"], seconds=round(r["seconds"], 3), edit_size=len(r["edits"]),
                           edits=r["edits"], held_pass=None, equivalent=None, correct=False, overfit=False)
                if seed is not None:
                    rec["seed"] = seed
                if dataset != "handwritten":
                    rec["dataset"] = dataset
                if r["plausible"]:
                    # Persist the exact candidate so RQ5 reviews the tested repair,
                    # rather than rerunning a potentially stochastic search later.
                    rec["repaired_facts"] = r["facts"]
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
            raw.parent.mkdir(parents=True, exist_ok=True)
            raw.write_text(json.dumps(records, indent=1, ensure_ascii=False), encoding="utf-8")
            save_cache()
    return True


def report(seed=None, dataset="handwritten"):
    records = json.loads(raw_path(seed, dataset).read_text(encoding="utf-8"))
    rep = aggregate(records)
    if dataset == "handwritten" and seed in (None, 7):
        save_report(rep)
        generate_charts(rep)
    else:   # extra runs: own report file, original report/charts untouched
        out = Path(f"results/{'' if dataset == 'handwritten' else dataset + '_'}evaluation_report_seed{seed if seed is not None else 7}.json")
        out.write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
        print(json.dumps(rep["overall"], indent=2))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--prepare", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--max-seconds", type=int, default=240)
    ap.add_argument("--seeds", type=int, nargs="+", help="multiple runs, e.g. --seeds 7 11 13 17 19")
    ap.add_argument("--stats", action="store_true", help="statistics over the runs given by --seeds")
    ap.add_argument("--dataset", choices=list(DATASETS), default="handwritten")
    ap.add_argument("--get-a4f", action="store_true", help="download + convert Alloy4Fun samples")
    ap.add_argument("--a4f-per-problem", type=int, default=5)
    ap.add_argument("--review-sheet", action="store_true", help="RQ5: export repairs for manual review")
    ap.add_argument("--review-size", type=int, default=50)
    ap.add_argument("--reviewers", type=int, choices=(1, 2), default=1,
                    help="number of human reviewers for the RQ5 sheet (default: 1)")
    ap.add_argument("--single-review", metavar="CSV",
                    help="RQ5: report one reviewer's labels; does not calculate Cohen's kappa")
    ap.add_argument("--kappa", metavar="CSV", help="RQ5: Cohen's kappa (requires two reviewers)")
    ap.add_argument("--external-baselines", action="store_true",
                    help="run ARepair and BeAFix (bash baselines/setup_baselines.sh first)")
    ap.add_argument("--independent-check", action="store_true",
                    help="re-check equivalence with the independent (non-Alloy) checker")
    a = ap.parse_args()

    ds.MODELS_DIR = DATASETS[a.dataset]
    if a.get_a4f:
        from .alloy4fun import build_a4f_models
        build_a4f_models(per_problem=a.a4f_per_problem)
    seeds = a.seeds or [None]
    for s in seeds:
        if a.prepare and a.dataset == "handwritten":
            prepare(s)
        if a.run and run(a.max_seconds, s, a.dataset):
            report(s, a.dataset)
        if a.report:
            report(s, a.dataset)
    if a.external_baselines:
        from .external_baselines import run_external
        for s in seeds:
            run_external(a.dataset, s)
            report(s, a.dataset)
    if a.stats:
        from .statistics_report import statistics
        statistics(a.seeds or [7], a.dataset)
    if a.review_sheet:
        from .review import make_sheet
        make_sheet(a.dataset, a.seeds or [None], size=a.review_size, reviewers=a.reviewers)
    if a.single_review:
        from .review import single_reviewer_report
        single_reviewer_report(Path(a.single_review))
    if a.kappa:
        from .review import kappa_report
        kappa_report(Path(a.kappa))
    if a.independent_check:
        from .independent import check_all
        check_all(a.dataset, a.seeds or [None])
