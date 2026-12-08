"""RQ5 manual review.

Supports a single reviewer (the default) without inventing inter-rater agreement,
plus an optional two-reviewer workflow with Cohen's kappa.
The blind review sheet and automatic key are written separately.
"""
import csv
import json
import random
from collections import Counter
from pathlib import Path

from . import dataset as ds
from .alloy_utils import split_facts

OUT = Path("results/review")
LABELS = ("correct", "incorrect")


def _auto_label(rec):
    if rec.get("correct"):
        return "correct"
    if rec.get("overfit"):
        return "overfit"
    return "not-equivalent"          # passed seen + held-out, failed bounded equivalence


def _facts_dict(facts):
    return {n: " ".join(b.split()) for n, b in facts}


def make_sheet(dataset="handwritten", seeds=(None,), size=50, rng_seed=0, reviewers=1):
    from .main import BUDGET, raw_path
    from .repair import repair
    recs = []
    for s in seeds:
        p = raw_path(s, dataset)
        if p.exists():
            for r in json.loads(p.read_text(encoding="utf-8")):
                if r.get("plausible"):
                    r.setdefault("seed", s)
                    recs.append(r)
    if not recs:
        raise SystemExit("no plausible repairs found — run the experiment first")
    # stratified sample over methods
    rng = random.Random(rng_seed)
    by_m = {}
    for r in recs:
        by_m.setdefault(r["method"], []).append(r)
    for v in by_m.values():
        rng.shuffle(v)
    picked, i = [], 0
    while len(picked) < min(size, len(recs)):
        for m in sorted(by_m):
            if i < len(by_m[m]) and len(picked) < size:
                picked.append(by_m[m][i])
        i += 1
    rows, keys = [], []
    for k, r in enumerate(picked, 1):
        spec, tests = ds.load_model(r["model"])
        base, ref_facts = split_facts(spec)
        fdir = ds.faults_dir(r["model"], r.get("seed"))
        _, faulty = split_facts((fdir / f"{r['fault']}.als").read_text(encoding="utf-8"))
        seed = r.get("seed")
        if r.get("repaired_facts"):
            # Use the exact candidate saved during evaluation (preferred and reproducible).
            out = dict(facts=[tuple(x) for x in r["repaired_facts"]],
                       edits=r.get("edits") or [f"{r['method']} repair"])
        elif r.get("external"):
            out = dict(facts=[tuple(x) for x in r["repaired_facts"]], edits=[f"{r['method']} repair"])
        else:
            # Backward compatibility for result files produced before candidate persistence.
            out = repair(base, faulty, tests, r["method"], budget=BUDGET, seed=1 if seed in (None, 7) else seed)
        ref, flt, rep = _facts_dict(ref_facts), _facts_dict(faulty), _facts_dict(out["facts"])
        changed = sorted(n for n in set(ref) | set(flt) | set(rep)
                         if not (ref.get(n) == flt.get(n) == rep.get(n)))
        fmt = lambda d: "\n".join(f"{n}: {d[n]}" if n in d else f"{n}: (absent)" for n in changed)
        rid = f"R{k:03d}"
        row = {"review_id": rid, "model": r["model"], "fault": r["fault"],
               "candidate_source": ("saved_raw_result" if r.get("repaired_facts")
                                    else "reconstructed_legacy_result"),
               "reference": fmt(ref), "faulty": fmt(flt), "repaired": fmt(rep),
               "repair_edits": " | ".join(out["edits"])}
        if reviewers == 1:
            row["reviewer"] = ""
        else:
            row["reviewer_A"] = ""
            row["reviewer_B"] = ""
        row["notes"] = ""
        rows.append(row)
        keys.append({"review_id": rid, "method": r["method"], "seed": seed if seed is not None else 7,
                     "auto_label": _auto_label(r)})
    OUT.mkdir(parents=True, exist_ok=True)
    sheet, key = OUT / "review_sheet.csv", OUT / "review_key.csv"
    for path, data in ((sheet, rows), (key, keys)):
        with open(path, "w", encoding="utf-8-sig", newline="") as f:     # BOM: opens cleanly in Excel
            w = csv.DictWriter(f, fieldnames=list(data[0]))
            w.writeheader()
            w.writerows(data)
    print(f"{len(rows)} repairs -> {sheet}\n(automatic verdicts hidden in {key} — do not open it before reviewing)")
    if reviewers == 1:
        print("Fill the reviewer column with: correct / incorrect / unsure.")
        print("Single-reviewer mode: Cohen's kappa is not calculated.")
    else:
        print("Fill reviewer_A and reviewer_B independently with: correct / incorrect / unsure.")


def single_reviewer_report(sheet_path, reviewer_col=None):
    """Summarize one person's review; deliberately does not calculate Cohen's kappa."""
    with open(sheet_path, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise SystemExit("review sheet is empty")
    fields = set(rows[0])
    if reviewer_col is None:
        reviewer_col = "reviewer" if "reviewer" in fields else "reviewer_A"
    if reviewer_col not in fields:
        raise SystemExit(f"reviewer column {reviewer_col!r} not found")

    key_path = Path(sheet_path).with_name("review_key.csv")
    auto = {}
    if key_path.exists():
        with open(key_path, encoding="utf-8-sig") as f:
            auto = {r["review_id"]: r["auto_label"] for r in csv.DictReader(f)}

    normalized = [(r, _norm(r.get(reviewer_col, ""))) for r in rows]
    invalid = [(r.get("review_id"), label) for r, label in normalized
               if label not in LABELS + ("unsure",)]
    if invalid:
        raise SystemExit(
            f"{len(invalid)} rows are blank or invalid in {reviewer_col}; "
            f"use correct / incorrect / unsure. Examples: {invalid[:3]}"
        )

    labeled = [(r, label) for r, label in normalized if label in LABELS]
    counts = Counter(label for _, label in labeled)
    compared = [(r, label, auto[r["review_id"]]) for r, label in labeled
                if r.get("review_id") in auto]
    disagreements = [r["review_id"] for r, label, automatic in compared
                     if (label == "correct") != (automatic == "correct")]
    agreement = (100 * sum((label == "correct") == (automatic == "correct")
                           for _, label, automatic in compared) / len(compared)
                 if compared else None)
    result = {
        "reviewed_rows": len(rows),
        "rated_rows": len(labeled),
        "unsure_rows": sum(label == "unsure" for _, label in normalized),
        "correct_count": counts.get("correct", 0),
        "incorrect_count": counts.get("incorrect", 0),
        "correct_percent_of_rated": round(100 * counts.get("correct", 0) / len(labeled), 1)
            if labeled else None,
        "automatic_comparison_rows": len(compared),
        "human_vs_automatic_agreement_percent": round(agreement, 1) if agreement is not None else None,
        "disagreements_with_automatic": disagreements,
        "cohens_kappa": None,
        "cohens_kappa_note": "Not applicable: only one reviewer; inter-rater reliability cannot be estimated.",
        "automatic_labels_collapsed": "correct vs incorrect (overfit and not-equivalent are both treated as incorrect)",
    }
    OUT.mkdir(parents=True, exist_ok=True)
    out_json = OUT / "single_reviewer_report.json"
    out_md = OUT / "single_reviewer_report.md"
    out_json.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    lines = ["# RQ5 — single-reviewer manual assessment", "",
             "| Measure | Result |", "|---|---:|"]
    for key, value in result.items():
        if isinstance(value, list):
            value = ", ".join(value) if value else "None"
        lines.append(f"| {key} | {value} |")
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return result


def cohen_kappa(a, b):
    """Cohen's kappa for two lists of labels of equal length."""
    n = len(a)
    if n == 0:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[c] * cb[c] for c in set(ca) | set(cb)) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def _interpret(k):
    if k is None:
        return "-"
    for lim, txt in ((0, "poor"), (0.2, "slight"), (0.4, "fair"), (0.6, "moderate"), (0.8, "substantial")):
        if k <= lim:
            return txt
    return "almost perfect"          # Landis & Koch (1977)


def _norm(x):
    x = (x or "").strip().lower()
    return {"c": "correct", "i": "incorrect", "u": "unsure", "درست": "correct", "نادرست": "incorrect"}.get(x, x)


def kappa_report(sheet_path):
    with open(sheet_path, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fields = set(reader.fieldnames or [])
    if not {"reviewer_A", "reviewer_B"}.issubset(fields):
        raise SystemExit(
            "Cohen's kappa requires two independent reviewers (reviewer_A and reviewer_B). "
            "For a single reviewer, use --single-review <CSV>."
        )
    key_path = Path(sheet_path).with_name("review_key.csv")
    auto = {}
    if key_path.exists():
        with open(key_path, encoding="utf-8-sig") as f:
            auto = {r["review_id"]: ("correct" if r["auto_label"] == "correct" else "incorrect")
                    for r in csv.DictReader(f)}
    A = [_norm(r["reviewer_A"]) for r in rows]
    B = [_norm(r["reviewer_B"]) for r in rows]
    bad = [(r["review_id"], a, b) for r, a, b in zip(rows, A, B)
           if a not in LABELS + ("unsure",) or b not in LABELS + ("unsure",)]
    if bad:
        raise SystemExit(f"!! {len(bad)} rows not filled correctly (use correct / incorrect / unsure), e.g. {bad[:3]}")
    both = [(r["review_id"], a, b) for r, a, b in zip(rows, A, B) if a in LABELS and b in LABELS]
    k_ab = cohen_kappa([a for _, a, _ in both], [b for _, _, b in both])
    res = {"reviewed": len(rows), "used_for_kappa": len(both),
           "unsure_rows": len(rows) - len(both),
           "agreement_%": round(100 * sum(a == b for _, a, b in both) / len(both), 1) if both else None,
           "kappa_A_vs_B": None if k_ab is None else round(k_ab, 3),
           "interpretation": _interpret(k_ab),
           "label_counts": {"A": dict(Counter(a for _, a, _ in both)), "B": dict(Counter(b for _, _, b in both))}}
    if auto:
        for who, idx in (("A", 1), ("B", 2)):
            pairs = [(t[idx], auto[t[0]]) for t in both if t[0] in auto]
            k = cohen_kappa([p for p, _ in pairs], [q for _, q in pairs])
            res[f"kappa_{who}_vs_automatic"] = None if k is None else round(k, 3)
        agreed = [(rid, a) for rid, a, b in both if a == b and rid in auto]
        res["consensus_vs_automatic_agreement_%"] = round(
            100 * sum(a == auto[rid] for rid, a in agreed) / len(agreed), 1) if agreed else None
        res["disagreements_with_automatic"] = [rid for rid, a in agreed if a != auto[rid]]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "kappa_report.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    md = ["# RQ5 — manual review\n", "| Measure | Value |", "|---|---|"]
    for k, v in res.items():
        md.append(f"| {k} | {v} |")
    (OUT / "kappa_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    return res
