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

**Important:** These methods are implemented within this project. They are not implementations of external repair tools such as ARepair or BeAFix.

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

The dataset is small, so these results should be interpreted as preliminary experimental evidence rather than statistically conclusive findings.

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

1. **Small dataset:** The experiments use five hand-written models and 20 injected faults, rather than a large public benchmark.
2. **Preliminary fault localization:** Localization is based on lexical overlap, not semantic analysis of Alloy formulas.
3. **Bounded equivalence:** Equivalence is checked only at scope 4; this is not a proof of equivalence for all possible instances.
4. **Limited repair operators:** The available mutation operators and templates do not cover every possible Alloy specification error.
5. **Fact-level editing:** The current repair process focuses on edits within fact bodies.
6. **Limited statistical evaluation:** The reported results come from one deterministic experimental run. Repeated runs and statistical significance testing remain future work.
7. **External baselines:** ARepair and BeAFix have not yet been integrated or evaluated.

The seen and held-out command sets are separate, but they are not fully balanced in terms of command types and properties. This should be considered when interpreting the evaluation results.

## 11. Future Work

Potential extensions include:

- Evaluating the approach on larger public Alloy benchmarks.
- Integrating external repair tools such as ARepair and BeAFix.
- Improving fault localization using semantic information.
- Expanding mutation operators and repair templates.
- Adding repeated experiments and statistical analysis.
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
│   └── validator.py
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

---

**Project type:** Bachelor's degree project  
**Language:** Python  
**Specification language:** Alloy  
**Analyzer:** Alloy Analyzer 6.x