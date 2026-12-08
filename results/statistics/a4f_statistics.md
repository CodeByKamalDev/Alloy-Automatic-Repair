# Statistics over 1 runs (seeds 7) — dataset: a4f

## Mean ± std over runs (95% CI)

| Method | Plausible % | Correct % | Overfitting % | Avg. candidates | Avg. time (s) |
|---|---:|---:|---:|---:|---:|
| PROPOSED | 33.3 ± 0.0 [n/a: need ≥2 runs] | 8.3 ± 0.0 [n/a: need ≥2 runs] | 75.0 ± 0.0 [n/a: need ≥2 runs] | 24.83 ± 0.0 [n/a: need ≥2 runs] | 20.23 ± 0.0 [n/a: need ≥2 runs] |
| NO_LOC | 33.3 ± 0.0 [n/a: need ≥2 runs] | 16.7 ± 0.0 [n/a: need ≥2 runs] | 50.0 ± 0.0 [n/a: need ≥2 runs] | 27.08 ± 0.0 [n/a: need ≥2 runs] | 21.65 ± 0.0 [n/a: need ≥2 runs] |
| NO_TPL | 25.0 ± 0.0 [n/a: need ≥2 runs] | 16.7 ± 0.0 [n/a: need ≥2 runs] | 33.3 ± 0.0 [n/a: need ≥2 runs] | 14.42 ± 0.0 [n/a: need ≥2 runs] | 10.9 ± 0.0 [n/a: need ≥2 runs] |
| MUT_ONLY | 16.7 ± 0.0 [n/a: need ≥2 runs] | 8.3 ± 0.0 [n/a: need ≥2 runs] | 50.0 ± 0.0 [n/a: need ≥2 runs] | 3.5 ± 0.0 [n/a: need ≥2 runs] | 2.72 ± 0.0 [n/a: need ≥2 runs] |
| AREPAIR | 33.3 ± 0.0 [n/a: need ≥2 runs] | 25.0 ± 0.0 [n/a: need ≥2 runs] | 0.0 ± 0.0 [n/a: need ≥2 runs] | n/a | 2.28 ± 0.0 [n/a: need ≥2 runs] |
| BEAFIX | 75.0 ± 0.0 [n/a: need ≥2 runs] | 41.7 ± 0.0 [n/a: need ≥2 runs] | 22.2 ± 0.0 [n/a: need ≥2 runs] | n/a | 13.71 ± 0.0 [n/a: need ≥2 runs] |

## Paired tests: PROPOSED vs. other methods (pooled over all runs)

| Comparison | Cases | Correct: only P / only other (McNemar p) | Plausible: only P / only other (p) | Candidates (Wilcoxon p) | Time (Wilcoxon p) |
|---|---:|---|---|---|---|
| PROPOSED_vs_NO_LOC | 12 | 0 / 1 (1.0) | 0 / 0 (1.0) | 24.83 vs 27.08 (0.4375) | 20.23 vs 21.65 (0.6377) |
| PROPOSED_vs_NO_TPL | 12 | 1 / 2 (1.0) | 2 / 1 (1.0) | 24.83 vs 14.42 (0.0703) | 20.23 vs 10.9 (0.0742) |
| PROPOSED_vs_MUT_ONLY | 12 | 1 / 1 (1.0) | 2 / 0 (0.5) | 24.83 vs 3.5 (0.0039) | 20.23 vs 2.72 (0.001) |
| PROPOSED_vs_AREPAIR | 12 | 1 / 3 (0.625) | 2 / 2 (1.0) | 24.83 vs n/a (n/a) | 20.23 vs 2.28 (0.0015) |
| PROPOSED_vs_BEAFIX | 12 | 0 / 4 (0.125) | 0 / 5 (0.0625) | 24.83 vs n/a (n/a) | 20.23 vs 13.71 (0.3804) |

p < 0.05 = statistically significant difference. Overfitting rate as defined in evaluation.py (seen pass, held-out fail).
