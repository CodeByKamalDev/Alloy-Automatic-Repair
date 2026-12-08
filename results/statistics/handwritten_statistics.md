# Statistics over 3 runs (seeds 7, 11, 13) — dataset: handwritten

## Mean ± std over runs (95% CI)

| Method | Plausible % | Correct % | Overfitting % | Avg. candidates | Avg. time (s) |
|---|---:|---:|---:|---:|---:|
| PROPOSED | 86.67 ± 7.64 [67.69, 100.0] | 53.33 ± 5.77 [38.99, 67.68] | 17.4 ± 1.51 [13.65, 21.15] | 12.93 ± 2.18 [7.51, 18.36] | 9.8 ± 0.29 [9.08, 10.52] |
| NO_LOC | 86.67 ± 7.64 [67.69, 100.0] | 56.67 ± 7.64 [37.69, 75.64] | 17.53 ± 6.77 [0.72, 34.35] | 16.4 ± 3.07 [8.77, 24.03] | 12.7 ± 0.38 [11.77, 13.64] |
| NO_TPL | 78.33 ± 5.77 [63.99, 92.68] | 53.33 ± 10.41 [27.48, 79.19] | 17.27 ± 4.73 [5.51, 29.03] | 13.85 ± 2.03 [8.81, 18.89] | 10.38 ± 0.45 [9.26, 11.49] |
| MUT_ONLY | 68.33 ± 2.89 [61.16, 75.5] | 56.67 ± 7.64 [37.69, 75.64] | 9.7 ± 10.84 [0.0, 36.63] | 9.13 ± 0.86 [7.0, 11.27] | 6.56 ± 0.81 [4.56, 8.56] |
| BEAFIX | 90.0 ± 0.0 [90.0, 90.0] | 65.0 ± 5.0 [52.58, 77.42] | 20.37 ± 8.5 [0.0, 41.48] | n/a | 9.39 ± 0.69 [7.68, 11.1] |

## Paired tests: PROPOSED vs. other methods (pooled over all runs)

| Comparison | Cases | Correct: only P / only other (McNemar p) | Plausible: only P / only other (p) | Candidates (Wilcoxon p) | Time (Wilcoxon p) |
|---|---:|---|---|---|---|
| PROPOSED_vs_NO_LOC | 60 | 2 / 4 (0.6875) | 0 / 0 (1.0) | 12.93 vs 16.4 (0.0052) | 9.8 vs 12.71 (0.0011) |
| PROPOSED_vs_NO_TPL | 60 | 2 / 2 (1.0) | 6 / 1 (0.125) | 12.93 vs 13.85 (1.0) | 9.8 vs 10.38 (0.3364) |
| PROPOSED_vs_MUT_ONLY | 60 | 5 / 7 (0.7744) | 12 / 1 (0.0034) | 12.93 vs 9.13 (0.0407) | 9.8 vs 6.56 (0.0706) |
| PROPOSED_vs_BEAFIX | 60 | 5 / 12 (0.1435) | 4 / 6 (0.7539) | 12.93 vs n/a (n/a) | 9.8 vs 9.39 (0.1686) |

p < 0.05 = statistically significant difference. Overfitting rate as defined in evaluation.py (seen pass, held-out fail).
