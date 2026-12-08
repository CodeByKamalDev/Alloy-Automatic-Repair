# Automatic Repair of Alloy Specifications
### Mutation, Repair Templates, Guided Search and Overfitting Control

Bachelor's degree project: a prototype for automatically repairing faulty Alloy specifications using mutation operators, repair templates, fault localization, and guided search with feedback from Alloy Analyzer.

A repair is not considered correct merely because it passes the tests used during search. Candidate repairs are additionally evaluated using held-out commands and a bounded equivalence check against the reference specification.

## 1. Project Overview

The project implements an experimental pipeline for:

- Generating faulty Alloy specifications using mutation operators.
- Localizing potentially faulty facts.
- Searching for repairs using mutation operators and repair templates.
- Guiding the search using Alloy Analyzer feedback.
- Evaluating candidate repairs on separate seen and held-out commands.
- Checking bounded equivalence against the original specification.
- Measuring repair effectiveness and computational cost.

## 2. Repair Pipeline

1. **Reference specifications:** Each model contains a correct reference specification in `models/<name>/spec.als`.
2. **Test commands:** `tests.als` contains `seen_*` and `held_*` commands. Seen commands guide the repair search; held-out commands are reserved for evaluation.
3. **Fault generation:** `src/dataset.py` generates single-edit and double-edit faulty specifications. Only faults detected by the seen commands are retained.
4. **Fault localization:** `src/localization.py` ranks facts using lexical overlap with commands that fail.
5. **Guided repair search:** `src/repair.py` uses seen-test feedback as its fitness signal and explores candidate repairs using bounded search.
6. **Independent evaluation:** `src/validator.py` checks candidate repairs against held-out commands. `src/equivalence.py` performs a bounded equivalence check against the reference specification at scope 4.
7. **Metrics and charts:** `src/evaluation.py` and `src/plot_results.py` generate evaluation reports and charts.

## 3. Methods Compared

All four methods are evaluated on the same dataset and experimental configuration.

| Method | Fault Localization | Repair Templates | Search Strategy |
|---|---|---|---|
| PROPOSED | Yes | Yes | Beam search |
| NO_LOC | No | Yes | Beam search |
| NO_TPL | Yes | No | Beam search |
| MUT_ONLY | No | No | Mutation-only search |

`NO_LOC` and `NO_TPL` are ablation variants. `MUT_ONLY` is an internal mutation-only baseline.

These four methods are implemented within this project. In addition, two **external repair tools** are run as baselines on the same faults (Section 13):

| Method | Tool | Applies to |
|---|---|---|
| AREPAIR | ARepair (Wang et al., ICST 2019) | Alloy4Fun data (needs instance/AUnit tests) |
| BEAFIX | BeAFix 2.8.7 (Gutiérrez Brida et al., ICSE 2021) | both datasets |

## 4. Experimental Dataset

The current experimental dataset contains:

- 5 hand-written Alloy models.
- 4 injected faults per model.
- 3 single-edit faults per model.
- 1 double-edit fault per model.
- 20 faulty specifications in total.

The models cover the following example domains:

- Student and course management
- Social networks
- Library systems
- Hotel systems
- File systems

The dataset is intended as a small experimental prototype, not as a public benchmark.

### Real data: Alloy4Fun

A second dataset uses **real faulty specifications written by students** on the Alloy4Fun platform: the Alloy4Fun repair benchmark (1,935 faulty submissions over 6 problems — classroom, cv, graphs, lts, production, trash — each paired with the instructor's reference), as packaged by the AlloySpecRepair project (MIT license, fixed commit). `src/alloy4fun.py` selects submissions (stratified per problem), converts each into this project's format (`models_a4f/<id>/`) and generates seen/held-out commands from the reference (Section 14). The same pipeline then runs on it unchanged with `--dataset a4f`.

## 5. Experimental Results

The following results were obtained from the latest experiment (`results_v2.json`).

| Method | Plausible Repairs | Correct Repairs | Plausible Rate | Correct Rate | Overfitting Rate | Avg. Candidates | Avg. Time (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| PROPOSED | 16 | 10 | 80% | 50% | 18.8% | 15.35 | 10.13 |
| NO_LOC | 16 | 10 | 80% | 50% | 25.0% | 19.65 | 13.00 |
| NO_TPL | 15 | 10 | 75% | 50% | 20.0% | 15.80 | 10.30 |
| MUT_ONLY | 14 | 10 | 70% | 50% | 21.4% | 9.50 | 6.24 |

### Interpretation

- All four methods achieved 10 correct repairs out of 20 faults (50%).
- PROPOSED reduced the average number of evaluated candidates compared with NO_LOC (15.35 versus 19.65).
- PROPOSED also reduced average execution time compared with NO_LOC (10.13 versus 13.00 seconds).
- Repair templates increased the number of plausible repairs compared with NO_TPL (16 versus 15), but did not increase the number of correct repairs.
- MUT_ONLY was faster, but produced fewer plausible repairs.
- PROPOSED had the lowest measured overfitting rate among the four methods.

These results suggest that localization can reduce search cost, while the current experiment does not demonstrate an improvement in the number of correct repairs.

The dataset is small, so these results should be interpreted as preliminary experimental evidence rather than statistically conclusive findings. Repeated runs with statistical tests (Section 15), the Alloy4Fun data (Section 14), the external baselines (Section 13), the manual review (Section 16) and the independent verification (Section 17) produce their own reports under `results/`.

## 6. Evaluation Metrics

- **Plausible repair:** A candidate that passes the seen commands used by the search.
- **Correct repair:** A plausible candidate that also passes all held-out commands and the bounded equivalence check.
- **Overfitting:** A candidate that passes the seen commands but fails at least one held-out command.
- **Average candidates:** Average number of candidates evaluated during search.
- **Average time:** Average repair-search execution time in seconds.
- **Edit size:** Average number of edits in plausible repairs.

The equivalence check is bounded to scope 4. It does not establish unrestricted mathematical equivalence.

## 7. Requirements

- Python 3
- Java 17 or later
- Alloy Analyzer 6.x
- Python dependencies listed in `requirements.txt`

The Alloy distribution JAR must be available locally. Set the `ALLOY_JAR` environment variable to its path before running the experiments.

## 8. Installation and Execution

### Google Colab / Linux — one step

```bash
bash setup.sh          # Java 17+, Alloy 6.2 as ./alloy.jar, Python packages
```

With `./alloy.jar` in place no `ALLOY_JAR` variable is needed. On Colab, open `notebooks/colab.ipynb` and run the cells in order: it uploads the project, runs `setup.sh` and every experiment below, and downloads the results.

### Windows PowerShell

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Set the Alloy JAR path (replace the example path with your actual installation path):

```powershell
$env:ALLOY_JAR = 'C:\path\to\org.alloytools.alloy.dist.jar'
```

Generate faulty specifications:

```powershell
python -m src.main --prepare
```

Run the experiments:

```powershell
python -m src.main --run --max-seconds 600
```

Generate the evaluation report:

```powershell
python -m src.main --report
```

The `ALLOY_JAR` environment variable must be set again when opening a new PowerShell session.

### Linux / macOS

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Set the Alloy JAR path:

```bash
export ALLOY_JAR=/path/to/org.alloytools.alloy.dist.jar
```

Run the project:

```bash
python3 -m src.main --prepare
python3 -m src.main --run --max-seconds 600
python3 -m src.main --report
```

## 9. Output Files

The project stores experiment outputs under `results/`.

Important files include:

- `results/raw/results_v2.json` — raw experiment results.
- `results/evaluation_report.json` — aggregated evaluation metrics.
- `results/charts/repair_rates.png` — repair-rate comparison.
- `results/charts/overfitting_rate.png` — overfitting comparison.
- `results/charts/avg_candidates.png` — average candidate count.
- `results/charts/avg_time.png` — average execution time.

## 10. Limitations and Threats to Validity

The current implementation has several limitations:

1. **Dataset size:** The hand-written dataset has 20 injected faults; the Alloy4Fun dataset adds real student faults, but the default demo selection (5 per problem) is a sample of the 1,935-submission benchmark.
2. **Preliminary fault localization:** Localization is based on lexical overlap, not semantic analysis of Alloy formulas.
3. **Bounded equivalence:** Equivalence is checked only at scope 4; this is not a proof of equivalence for all possible instances.
4. **Limited repair operators:** The available mutation operators and templates do not cover every possible Alloy specification error.
5. **Fact-level editing:** The current repair process focuses on edits within fact bodies.
6. **Statistical evaluation:** Repeated runs use different seeds (different injected faults and search order); with few runs the confidence intervals are wide.
7. **External baselines:** ARepair accepts only instance (AUnit) tests, so it runs on the Alloy4Fun data but not on the hand-written models (property tests). BeAFix needs the suspicious expressions marked: on the hand-written models the injected faulty fact(s) are marked (as in BeAFix's own evaluation, so BeAFix gets perfect fault localization, which the project's methods do not); on Alloy4Fun every fact is marked. Candidate counts reported by the external tools are not directly comparable to this project's counts.
8. **Independent verification:** the independent checker works at scope 3 (Alloy at scope 4) and samples worlds when there are too many to enumerate; it does not support Alloy modules (e.g. `util/ordering`).

The seen and held-out command sets are separate, but they are not fully balanced in terms of command types and properties. This should be considered when interpreting the evaluation results.

## 11. Future Work

Potential extensions include:

- Running on the full Alloy4Fun benchmark instead of a sample.
- Improving fault localization using semantic information.
- Expanding mutation operators and repair templates.
- Improving the held-out test design.
- Exploring larger scopes and stronger equivalence checks.

## 12. Project Structure

```text
AlloyRepairProject/
├── src/
│   ├── alloy_utils.py
│   ├── dataset.py
│   ├── evaluation.py
│   ├── main.py
│   ├── equivalence.py
│   ├── plot_results.py
│   ├── repair.py
│   ├── mutation.py
│   ├── localization.py
│   ├── validator.py
│   ├── statistics_report.py   # repeated runs: mean ± std, 95% CI, McNemar, Wilcoxon
│   ├── review.py              # RQ5: blind review sheet + Cohen's kappa
│   ├── independent.py         # independent (non-Alloy) equivalence checker
│   ├── alloy4fun.py           # real data: Alloy4Fun benchmark -> models_a4f/
│   └── external_baselines.py  # ARepair and BeAFix
├── baselines/
│   └── setup_baselines.sh     # installs ARepair and BeAFix into baselines/tools/
├── notebooks/
│   └── colab.ipynb
├── setup.sh
├── models/
│   ├── student_course/
│   ├── social/
│   ├── library/
│   ├── hotel/
│   └── filesystem/
├── results/
│   ├── raw/
│   ├── charts/
│   └── evaluation_report.json
├── requirements.txt
└── README.md
```


## 13. External Baselines: ARepair and BeAFix

```bash
bash baselines/setup_baselines.sh                        # once (Linux / Colab / WSL)
python3 -m src.main --dataset a4f --external-baselines   # ARepair + BeAFix on Alloy4Fun
python3 -m src.main --external-baselines                 # BeAFix on the hand-written models
```

- **ARepair** (fixed commit `dacd87d`) is compiled from source with `javac --release 8` against its bundled Alloy 4.2 jar, Guava 25.1 and commons-cli 1.4 (its Maven build is not needed). Command: `patcher.Patcher -s 3 -c 3 -g all-combinations -e -h 1000 -p 10 -d 10000`, the settings of ARepair's own experiments.
- **BeAFix 2.8.7** is the official release jar, run through its command-line class `AStrykerCLI ... REPAIR --timeout 5 --maxdepth 3`.
- **Same information as the project's methods:** both tools receive only the **seen** commands. ARepair gets them as AUnit tests (`run tK for 3 expect 1/0`); BeAFix gets them as commands with `expect`, with the faulty fact body marked `{#m#() ...}` (hand-written models: the injected fact(s); Alloy4Fun: every fact).
- **SAT4J on the classpath:** the BeAFix release jar does not bundle SAT4J; without it every candidate fails with `NoClassDefFoundError` and BeAFix reports `REPAIR NOT FOUND` for everything. `external_baselines.py` therefore adds Alloy's jar (which contains SAT4J) to BeAFix's classpath.
- **Same evaluation:** a tool's repair is re-checked with Alloy 6 on the seen commands, then judged on the held-out commands and the bounded equivalence check exactly like the other methods. Results are added to the same raw result file (methods `AREPAIR`, `BEAFIX`), so `--report` and `--stats` include them.
- Time limit: 300 s per fault and tool.

## 14. Real Data: Alloy4Fun

```bash
python3 -m src.main --get-a4f --a4f-per-problem 5          # download + convert (6 problems x 5)
python3 -m src.main --dataset a4f --run --max-seconds 10000
python3 -m src.main --dataset a4f --report
```

For every selected student submission, the faulty predicate becomes a fact (`spec.als`: reference body, `faults/F01.als`: student's body), so "is the predicate true in world W" becomes "is world W allowed by the facts". Alloy generates small worlds where the reference is true (`pos`), false (`neg`), or where student and reference disagree (`diff`); each world becomes an exact test predicate:

- expected true → `seen_tK: run tK for 3` · expected false → `seen_tK: check Not_tK for 3`
- **seen** = 1 diff + 2 pos + 2 neg; **held-out** = the rest.

Every test is validated on the reference (must pass). Submissions that do not compile, are equivalent to the reference at scope 3, or are not detected by the seen tests are dropped. Raw results: `results/raw/a4f_results_seed7.json`.

## 15. Repeated Runs and Statistics

The results shipped in `results/statistics/` come from 3 runs of the hand-written models (seeds 7, 11, 13) and only 1 run of the 12 Alloy4Fun samples (seed 7). The Alloy4Fun result is therefore descriptive only: its between-run confidence interval is not estimable yet. More seeds can be added with the commands below.

```bash
python3 -m src.main --prepare --run --seeds 7 11 13 17 19 --max-seconds 10000
python3 -m src.main --stats --seeds 7 11 13 17 19
python3 -m src.main --dataset a4f --run --seeds 7 11 13 && python3 -m src.main --dataset a4f --stats --seeds 7 11 13
```

- Seed 7 is the original run (`faults/`, `results_v2.json`, unchanged). Every other seed injects a new set of faults (`models/<m>/faults_s<seed>/`) and uses a different search order; results go to `results/raw/results_seed<seed>.json`. On Alloy4Fun the faults are fixed (real submissions) and the seed changes the search order.
- `--stats` writes `results/statistics/<dataset>_statistics.{json,md}` and a chart with error bars:
  - per method: **mean ± standard deviation** over the runs and a **95% t confidence interval**;
  - percentage intervals are clipped to the valid [0, 100] range;
  - with only one run, the confidence interval is reported as **n/a** (between-run uncertainty cannot be estimated).
  - **paired tests, PROPOSED vs. every other method**, pooled over all (run, model, fault) cases: **McNemar's exact test** on correct and plausible repairs, **Wilcoxon signed-rank test** on candidates and time. p < 0.05 = significant.

## 16. Manual Review (RQ5) and Cohen's Kappa

```bash
python3 -m src.main --review-sheet --review-size 50          # -> results/review/review_sheet.csv
python3 -m src.main --kappa results/review/review_sheet.csv  # after two people filled it in
```

1. The sheet lists up to 50 plausible repairs (stratified over methods). For each: the reference, faulty and repaired version of every fact that differs, and the edits. It is **blind**: the automatic verdict is in `review_key.csv` — do not open it before reviewing.
2. Two reviewers fill `reviewer_A` and `reviewer_B` **independently**: `correct` (same meaning as the reference), `incorrect`, or `unsure`.
3. `--kappa` reports agreement, **Cohen's κ** between the reviewers (with the Landis & Koch interpretation), κ of each reviewer against the automatic verdict, and the repairs where the reviewers' consensus disagrees with the automatic verdict → `results/review/kappa_report.{json,md}`.

## 17. Independent Verification

```bash
python3 -m src.main --independent-check                     # hand-written models
python3 -m src.main --dataset a4f --independent-check       # Alloy4Fun
```

`src/independent.py` is a separate implementation of Alloy's relational semantics in pure Python — its own parser, its own world enumerator and its own evaluator; no Alloy, Kodkod or SAT solver. It re-checks the bounded equivalence *reference facts ⇔ repaired facts* for every plausible repair (all worlds up to scope 3, or 50,000 random worlds when there are more than 200,000) and compares its verdict with Alloy's (scope 4):

| Alloy (scope 4) | Independent (scope 3) | Meaning |
|---|---|---|
| same verdict | same verdict | **agree** |
| not equivalent | equivalent | allowed: the difference needs 4 atoms or was not sampled |
| equivalent | not equivalent | **CONFLICT** — must never happen (every scope-3 world is a scope-4 world) |

Report: `results/independent/<dataset>_independent_check.{json,md}`. The checker supports only a subset of Alloy syntax; unsupported modules/features or expressions are reported as `unsupported`, not silently counted as agreement. In the currently shipped reports, handwritten has 10 unsupported of 246 checked (99.6% agreement among the 236 supported cases); Alloy4Fun has 9 unsupported of 26 checked (100% agreement among the 17 supported cases). These percentages do **not** apply to unsupported cases and must be reported with the denominators.

---

**Project type:** Bachelor's degree project  
**Language:** Python  
**Specification language:** Alloy  
**Analyzer:** Alloy Analyzer 6.x