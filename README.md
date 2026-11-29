\# Automatic Repair of Alloy Models Using Mutation and Repair Patterns



\## Project Overview



This project implements a prototype system for automatic repair of Alloy models using mutation testing and predefined repair patterns.



The system generates faulty Alloy models, detects violations using Alloy Analyzer, applies predefined repair patterns, and validates the repaired models.



\## Technologies Used



\- Python

\- Alloy Analyzer

\- Java

\- Git and GitHub

\- Matplotlib



\## Project Structure



```text

AlloyRepairProject/

├── models/

│   ├── original.als

│   └── mutants/

├── repaired/

├── results/

│   ├── charts/

│   ├── evaluation\_report.json

│   └── experiment\_history.json

├── src/

│   ├── main.py

│   ├── mutation.py

│   ├── repair.py

│   ├── validator.py

│   ├── evaluation.py

│   └── plot\_results.py

├── README.md

├── requirements.txt

└── .gitignore

```



\## System Workflow



1\. Validate the original Alloy model.

2\. Generate mutated versions of the original model.

3\. Validate mutated models using Alloy Analyzer.

4\. Detect counterexamples.

5\. Apply predefined repair patterns.

6\. Validate repaired models.

7\. Calculate performance metrics.

8\. Generate evaluation charts.



\## Mutation Operators



Two mutation operators are implemented:



\- Replace `one s.groups` with `lone s.groups`.

\- Replace `one s.groups` with `some s.groups`.



\## Repair Patterns



Two predefined repair patterns are implemented:



\- Replace `lone s.groups` with `one s.groups`.

\- Replace `some s.groups` with `one s.groups`.



\## Experimental Results



The prototype was evaluated using two mutated models.



\- Total mutants: 2

\- Detected mutants: 2

\- Successful repairs: 2

\- Failed repairs: 0

\- Detection rate: 100%

\- Repair success rate: 100%



These results apply only to the tested mutations and predefined repair patterns.



\## How to Run



\### Requirements



\- Python 3

\- Java

\- Alloy Analyzer JAR file

\- Matplotlib



Install Python dependencies:



```bash

pip install -r requirements.txt

```



Make sure the Alloy Analyzer JAR file is configured correctly in the validator module.



Run the project from its root directory:



```bash

python -m src.main

```



\## Limitations



This project is a prototype and does not provide general-purpose repair for all Alloy models.



The repair process relies on predefined patterns and has been evaluated using a limited number of mutation operators.



Validation results are limited to the specified Alloy analysis scope.



\## Future Work



\- Support additional mutation operators.

\- Develop more repair patterns.

\- Improve automatic repair strategies.

\- Evaluate the system on larger Alloy models.

\- Perform more extensive experiments.



\## Author



Bachelor's Degree Project



\*\*Title:\*\* Automatic Repair of Alloy Models Using Mutation and Repair Patterns

