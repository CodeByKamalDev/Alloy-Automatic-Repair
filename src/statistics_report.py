"""Statistics over several independent runs (different seeds -> different injected faults
and different search order).

* per method: mean ± standard deviation over the runs, and a 95% confidence interval;
* paired significance tests PROPOSED vs. every other method, pooled over all
  (run, model, fault) cases:
    - McNemar's exact test on 'correct' and on 'plausible' (binary, paired);
    - Wilcoxon signed-rank test on 'candidates' and 'seconds' (cost, paired).

Output: results/statistics/<dataset>_statistics.json and .md, and a chart with error bars.
"""
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev

from scipy import stats as sps

from .evaluation import _stats

OUT = Path("results/statistics")
METRICS = ["plausible_rate_%", "correct_rate_%", "overfitting_rate_%"]
COSTS = ["avg_candidates", "avg_seconds"]
EXTERNAL = {"AREPAIR", "BEAFIX"}
ORDER = ["PROPOSED", "NO_LOC", "NO_TPL", "MUT_ONLY", "AREPAIR", "BEAFIX"]


def _load(seeds, dataset):
    from .main import raw_path
    runs = {}
    for s in seeds:
        p = raw_path(s, dataset)
        if not p.exists():
            print(f"!! missing run for seed {s}: {p} — run it first (--run --seeds {s})")
            continue
        runs[s] = json.loads(p.read_text(encoding="utf-8"))
    return runs


def _ci95(vals, bounded=False):
    """95% t interval for the mean across independent runs.

    A single run cannot estimate between-run uncertainty, so return None rather
    than presenting a degenerate point as a confidence interval. Percentage
    intervals are clipped to their possible [0, 100] range and flagged in output.
    """
    if len(vals) < 2:
        return None
    h = sps.t.ppf(0.975, len(vals) - 1) * stdev(vals) / len(vals) ** 0.5
    m = mean(vals)
    lo, hi = m - h, m + h
    if bounded:
        lo, hi = max(0.0, lo), min(100.0, hi)
    return [round(lo, 2), round(hi, 2)]


def _mcnemar(a, b):
    """Exact McNemar test on paired booleans. Returns (b01, b10, p)."""
    b01 = sum(1 for x, y in zip(a, b) if x and not y)      # only PROPOSED succeeded
    b10 = sum(1 for x, y in zip(a, b) if y and not x)      # only the other method succeeded
    n = b01 + b10
    p = 1.0 if n == 0 else min(1.0, sps.binomtest(b01, n, 0.5).pvalue)
    return b01, b10, round(p, 4)


def _wilcoxon(a, b):
    diffs = [x - y for x, y in zip(a, b)]
    if not any(diffs):
        return None, 1.0
    r = sps.wilcoxon(a, b, zero_method="wilcox")
    return round(float(r.statistic), 2), round(float(r.pvalue), 4)


def statistics(seeds, dataset="handwritten"):
    runs = _load(seeds, dataset)
    if not runs:
        raise SystemExit("no runs found")
    # ---- mean ± std over runs ----------------------------------------------------
    per_run = defaultdict(lambda: defaultdict(list))      # method -> metric -> [value per run]
    for s, recs in runs.items():
        by_m = defaultdict(list)
        for r in recs:
            by_m[r["method"]].append(r)
        for m, rs in by_m.items():
            st = _stats(rs)
            for k in METRICS:
                per_run[m][k].append(st[k])
            for k in COSTS:
                per_run[m][k].append(st[k]["mean"])
            per_run[m]["faults"].append(st["faults"])
    summary = {}
    for m in [x for x in ORDER if x in per_run]:
        summary[m] = {
            k: dict(mean=round(mean(v), 2), std=round(stdev(v), 2) if len(v) > 1 else 0.0,
                    ci95=_ci95(v, bounded=(k in METRICS)), per_run=v,
                    ci95_note=("t interval clipped to the metric's valid range [0, 100]"
                               if k in METRICS else
                               "not estimable from one run" if len(v) < 2 else "t interval"))
            for k, v in per_run[m].items()
        }
    # ---- paired tests, pooled over (run, model, fault) -------------------------------
    case = {}
    for s, recs in runs.items():
        for r in recs:
            case[(s, r["model"], r["fault"], r["method"])] = r
    keys = sorted({k[:3] for k in case})
    tests = {}
    for other in [x for x in ORDER if x != "PROPOSED" and x in per_run]:
        ks = [k for k in keys if k + ("PROPOSED",) in case and k + (other,) in case]
        P = [case[k + ("PROPOSED",)] for k in ks]
        O = [case[k + (other,)] for k in ks]
        t = {"paired_cases": len(ks)}
        if not ks:
            for field in ("correct", "plausible"):
                t[f"mcnemar_{field}"] = dict(only_PROPOSED=None, only_other=None, p_value="n/a")
            t["wilcoxon_candidates"] = dict(statistic=None, p_value="n/a", mean_PROPOSED="n/a", mean_other="n/a")
            t["wilcoxon_seconds"] = dict(statistic=None, p_value="n/a", mean_PROPOSED="n/a", mean_other="n/a")
            tests[f"PROPOSED_vs_{other}"] = t
            continue
        for field in ("correct", "plausible"):
            b01, b10, p = _mcnemar([bool(x[field]) for x in P], [bool(x[field]) for x in O])
            t[f"mcnemar_{field}"] = dict(only_PROPOSED=b01, only_other=b10, p_value=p)
        for field in ("candidates", "seconds"):
            if field == "candidates" and other in EXTERNAL:
                # external tools count candidates their own way (or not at all): not comparable
                t["wilcoxon_candidates"] = dict(statistic=None, p_value="n/a",
                                                mean_PROPOSED=round(mean(x[field] for x in P), 2),
                                                mean_other="n/a")
                continue
            w, p = _wilcoxon([x[field] for x in P], [x[field] for x in O])
            t[f"wilcoxon_{field}"] = dict(statistic=w, p_value=p,
                                         mean_PROPOSED=round(mean(x[field] for x in P), 2),
                                         mean_other=round(mean(x[field] for x in O), 2))
        tests[f"PROPOSED_vs_{other}"] = t
    result = dict(dataset=dataset, seeds=list(runs), runs=len(runs),
                  cases_per_run={s: len({(r['model'], r['fault']) for r in recs}) for s, recs in runs.items()},
                  summary=summary, paired_tests=tests,
                  note="p < 0.05 = statistically significant difference. Overfitting rate as "
                       "defined in evaluation.py (seen pass, held-out fail).")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{dataset}_statistics.json").write_text(json.dumps(result, indent=2, ensure_ascii=False),
                                                     encoding="utf-8")
    md = _markdown(result)
    (OUT / f"{dataset}_statistics.md").write_text(md, encoding="utf-8")
    _chart(result, OUT / f"{dataset}_repair_rates_multi_run.png")
    print(md)
    return result


def _markdown(r):
    L = [f"# Statistics over {r['runs']} runs (seeds {', '.join(map(str, r['seeds']))}) — dataset: {r['dataset']}\n",
         "## Mean ± std over runs (95% CI)\n",
         "| Method | Plausible % | Correct % | Overfitting % | Avg. candidates | Avg. time (s) |",
         "|---|---:|---:|---:|---:|---:|"]
    for m, s in r["summary"].items():
        cell = lambda k: ("n/a" if k == "avg_candidates" and m in EXTERNAL else
                          f"{s[k]['mean']} ± {s[k]['std']} [n/a: need ≥2 runs]" if s[k]['ci95'] is None else
                          f"{s[k]['mean']} ± {s[k]['std']} [{s[k]['ci95'][0]}, {s[k]['ci95'][1]}]")
        L.append(f"| {m} | {cell('plausible_rate_%')} | {cell('correct_rate_%')} | "
                 f"{cell('overfitting_rate_%')} | {cell('avg_candidates')} | {cell('avg_seconds')} |")
    L += ["\n## Paired tests: PROPOSED vs. other methods (pooled over all runs)\n",
          "| Comparison | Cases | Correct: only P / only other (McNemar p) | "
          "Plausible: only P / only other (p) | Candidates (Wilcoxon p) | Time (Wilcoxon p) |",
          "|---|---:|---|---|---|---|"]
    for name, t in r["paired_tests"].items():
        mc, mp = t["mcnemar_correct"], t["mcnemar_plausible"]
        wc, ws = t["wilcoxon_candidates"], t["wilcoxon_seconds"]
        L.append(f"| {name} | {t['paired_cases']} | {mc['only_PROPOSED']} / {mc['only_other']} ({mc['p_value']}) | "
                 f"{mp['only_PROPOSED']} / {mp['only_other']} ({mp['p_value']}) | "
                 f"{wc['mean_PROPOSED']} vs {wc['mean_other']} ({wc['p_value']}) | "
                 f"{ws['mean_PROPOSED']} vs {ws['mean_other']} ({ws['p_value']}) |")
    L.append(f"\n{r['note']}\n")
    return "\n".join(L)


def _chart(r, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    labels = list(r["summary"])
    x = range(len(labels))
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for off, key, name in ((-.2, "plausible_rate_%", "Plausible"), (.2, "correct_rate_%", "Correct")):
        ax.bar([i + off for i in x], [r["summary"][m][key]["mean"] for m in labels], .4,
               yerr=[r["summary"][m][key]["std"] for m in labels], capsize=4, label=name)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 105)
    ax.set_ylabel("% of faults (mean ± std over runs)")
    ax.set_title(f"Repair rate over {r['runs']} runs ({r['dataset']})")
    ax.legend()
    ax.grid(axis="y", alpha=.3)
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
