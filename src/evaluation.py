"""Metrics per method: repair rate, correct-repair rate, overfitting rate, cost, edit size."""
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev

RESULTS_DIR = Path("results")


def avg_std(values):
    if not values:
        return {"mean": 0, "std": 0}
    return {
        "mean": round(mean(values), 2),
        "std": round(stdev(values), 2) if len(values) > 1 else 0
    }


def _stats(rs):
    n = len(rs)

    pl = [r for r in rs if r.get("plausible", False)]
    ok = [r for r in rs if r.get("correct", False)]
    overfit = [r for r in rs if r.get("overfit", False)]

    errors = [
        r for r in rs
        if r.get("validation_error", False)
    ]

    equivalence_errors = [
        r for r in rs
        if r.get("equivalence_error", False)
    ]

    # Only repairs with an actual held-out evaluation
    # are included in the overfitting-rate denominator.
    evaluated = [
        r for r in pl
        if r.get("held_pass") is not None
        and not r.get("validation_error", False)
    ]

    return {
        "faults": n,
        "plausible_repairs": len(pl),
        "correct_repairs": len(ok),
        "overfitting_repairs": len(overfit),
        "validation_errors": len(errors),
        "equivalence_errors": len(equivalence_errors),

        "plausible_rate_%": round(
            100 * len(pl) / n, 1
        ) if n else 0,

        "correct_rate_%": round(
            100 * len(ok) / n, 1
        ) if n else 0,

        "overfitting_rate_%": round(
            100 * len(overfit) / len(evaluated), 1
        ) if evaluated else 0,

        "avg_candidates": avg_std(
            [r["candidates"] for r in rs]
        ),

        "avg_seconds": avg_std(
            [r["seconds"] for r in rs]
        ),

        "avg_edit_size": avg_std(
            [r["edit_size"] for r in pl]
        ),
    }


def aggregate(records):
    by_method = defaultdict(list)
    by_order = defaultdict(list)
    by_model = defaultdict(list)

    for r in records:
        by_method[r["method"]].append(r)
        by_order[(r["method"], r["order"])].append(r)
        by_model[(r["method"], r["model"])].append(r)

    return {
        "overall": {
            m: _stats(v) for m, v in by_method.items()
        },
        "by_fault_order": {
            f"{m}|{o}-edit": _stats(v)
            for (m, o), v in sorted(by_order.items())
        },
        "by_model": {
            f"{m}|{mod}": _stats(v)
            for (m, mod), v in sorted(by_model.items())
        },
    }


def save_report(rep):
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / "evaluation_report.json"

    path.write_text(
        json.dumps(rep, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print(json.dumps(rep["overall"], indent=2))