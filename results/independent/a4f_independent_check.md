# Independent verification of bounded equivalence

Alloy (scope 4) vs. an independent Python evaluator (scope 3, no SAT solver).

| Measure | Value |
|---|---|
| dataset | a4f |
| checked | 26 |
| agree | 17 |
| needs-larger-scope | 0 |
| CONFLICT | 0 |
| unsupported | 9 |
| agreement_%_of_supported | 100.0 |

| Model | Fault | Method | Alloy | Independent | Mode | Worlds | Result |
|---|---|---|---|---|---|---:|---|
| production_inv1_4 | F01 | PROPOSED | equivalent | unsupported | - | - | unsupported |
| production_inv1_4 | F01 | NO_LOC | equivalent | unsupported | - | - | unsupported |
| trash_inv10_15 | F01 | PROPOSED | not-equivalent | not-equivalent | exhaustive | 534 | agree |
| trash_inv10_15 | F01 | NO_LOC | not-equivalent | not-equivalent | exhaustive | 534 | agree |
| trash_inv10_15 | F01 | NO_TPL | not-equivalent | not-equivalent | exhaustive | 534 | agree |
| trash_inv10_15 | F01 | MUT_ONLY | not-equivalent | not-equivalent | exhaustive | 534 | agree |
| graphs_acyclic_3 | F01 | AREPAIR | equivalent | unsupported | - | - | unsupported |
| trash_inv10_15 | F01 | AREPAIR | equivalent | unsupported | - | - | unsupported |
| classroom_inv1_7 | F01 | PROPOSED | not-equivalent | not-equivalent | sampled | 11 | agree |
| classroom_inv1_7 | F01 | NO_LOC | equivalent | equivalent | sampled | 50000 | agree |
| classroom_inv1_7 | F01 | NO_TPL | equivalent | equivalent | sampled | 50000 | agree |
| classroom_inv1_7 | F01 | MUT_ONLY | equivalent | equivalent | sampled | 50000 | agree |
| production_inv2_14 | F01 | PROPOSED | not-equivalent | unsupported | - | - | unsupported |
| production_inv2_14 | F01 | NO_LOC | not-equivalent | unsupported | - | - | unsupported |
| trash_inv1_2 | F01 | NO_TPL | equivalent | equivalent | exhaustive | 5223 | agree |
| classroom_inv1_7 | F01 | AREPAIR | equivalent | equivalent | sampled | 50000 | agree |
| trash_inv1_2 | F01 | AREPAIR | not-equivalent | unsupported | - | - | unsupported |
| classroom_inv1_7 | F01 | BEAFIX | equivalent | equivalent | sampled | 50000 | agree |
| cv_inv1_10 | F01 | BEAFIX | not-equivalent | not-equivalent | sampled | 18 | agree |
| cv_inv2_40 | F01 | BEAFIX | equivalent | equivalent | sampled | 50000 | agree |
| graphs_acyclic_3 | F01 | BEAFIX | not-equivalent | not-equivalent | exhaustive | 13 | agree |
| graphs_complete_23 | F01 | BEAFIX | not-equivalent | not-equivalent | exhaustive | 10 | agree |
| production_inv1_4 | F01 | BEAFIX | equivalent | unsupported | - | - | unsupported |
| production_inv2_14 | F01 | BEAFIX | equivalent | unsupported | - | - | unsupported |
| trash_inv10_15 | F01 | BEAFIX | not-equivalent | not-equivalent | exhaustive | 534 | agree |
| trash_inv1_2 | F01 | BEAFIX | equivalent | equivalent | exhaustive | 5223 | agree |
