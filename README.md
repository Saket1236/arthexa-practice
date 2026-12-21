# Arthexa Foundation Practice

I’m [Saket Kulthe](./about-me.md). This repository tracks my Arthexa training, from setting up Python and working in PowerShell to writing, testing and debugging small programs.

[Foundation guide](./Arthexa%20Foundation%20Guide.pdf) · [Exercise folders](./arthexa-practice/) · [Commit history](https://github.com/Saket1236/arthexa-practice/commits/main/)

## Where to start

For a quick review, compare the [original bill splitter](./arthexa-practice/Day%202/Task3/bill_splitter.py) with the [validated version](./arthexa-practice/Day%202/Task5/bill_splitter.py). Both calculate the same share for valid inputs. Entering zero people shows the difference. The first version tries to divide by zero. The second explains the error and exits before dividing.

For a performance comparison, open [Task 6](./arthexa-practice/Day%202/Task6/). For a record of how I diagnosed and fixed three bugs, read the [Task 8 debug log](./arthexa-practice/Day%202/Task8/debug-log.md).

## Day 1 · Development setup and PowerShell

| Files | What to review |
| --- | --- |
| [Setup checks](./arthexa-practice/Day%201/setup-check.txt) and [hello.py](./arthexa-practice/Day%201/hello.py) | Check the development environment, print the Python version and run a simple calculation. |
| [Commands.txt](./arthexa-practice/Day%201/Shell_Commands_Practice/Commands.txt) and [Commands_Prac.txt](./arthexa-practice/Day%201/Shell_Commands_Practice/Commands_Prac.txt) | Review the shell commands and practice examples. |
| [Execution transcript](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/Steps_Sell_Execution.txt) and [hunt folder](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/hunt/) | Follow the commands used to create folders, copy files and list the results. The empty text files are part of the exercise. |

Additional practice notes are in [notes/A.txt](./arthexa-practice/notes/A.txt).

## Day 2 · Computational thinking and Python

| Task | What I practiced | Files |
| --- | --- | --- |
| 1. Decomposition | Broke making a cup of chai into an 18-step algorithm. | [Chai exercise](./arthexa-practice/Day%202/ct-note.md) |
| 2. Pseudocode | Traced an ATM withdrawal and found the second-largest distinct number in one pass. | [Algorithms and dry runs](./arthexa-practice/Day%202/Algorithms.md) |
| 3. Functions | Separated tip calculation from the calculation of each person’s share. | [Problem definition](./arthexa-practice/Day%202/Task3/problem-definition.md) · [bill_splitter.py](./arthexa-practice/Day%202/Task3/bill_splitter.py) |
| 4. Abstraction | Selected the details needed for a route diagram, a train ticket summary and a cricket run rate. | [Route diagram](./arthexa-practice/Day%202/Task4/Daily%20travel%20route.png) · [models.py](./arthexa-practice/Day%202/Task4/models.py) |
| 5. Input validation | Checked for a positive finite bill, a tip from 0 to 100% and a whole number of people greater than zero. | [bill_splitter.py](./arthexa-practice/Day%202/Task5/bill_splitter.py) · [Error cases](./arthexa-practice/Day%202/Task5/error-table.md) |
| 6. Algorithm efficiency | Compared nested loops with a set for detecting duplicates. Timed both methods on 5,000, 10,000 and 20,000 distinct integers. | [duplicates.py](./arthexa-practice/Day%202/Task6/duplicates.py) · [Evaluation notes](./arthexa-practice/Day%202/Task6/evaluation-notes.md) |
| 7. Dictionaries | Generated a marks report, checked for duplicate subjects and updated the report after accepting a score from 0 to 100. | [marks_report.py](./arthexa-practice/Day%202/Task7/marks_report.py) |
| 8. Debugging | Fixed syntax, logic and runtime errors in a marks calculation and documented each fix. | [Corrected buggy.py](./arthexa-practice/Day%202/Task8/buggy.py) · [Debug log](./arthexa-practice/Day%202/Task8/debug-log.md) |

## Run the exercises

Use Git and Python 3 in PowerShell. The examples use the Python standard library.

### 1. Clone the repository and check Python

```powershell
git clone https://github.com/Saket1236/arthexa-practice.git
Set-Location .\arthexa-practice
python ".\arthexa-practice\Day 1\hello.py"
```

If you already have PowerShell open at the repository root, run only the Python command. The repeated folder name is intentional. The outer folder contains this README, and the inner one contains the exercises. The last line should read `Calculation test: 30`.

### 2. Try the validated bill splitter

From the repository root, run the following commands.

```powershell
Set-Location ".\arthexa-practice\Day 2"
python .\Task5\bill_splitter.py
```

Enter `1000` for the bill, `10` for the tip percentage and `4` for the number of people. The expected output is

```text
Total bill including tip: 1100.00
Amount per person: 275.00
```

Run it again with `0` people to check the validation message.

### 3. Explore the other scripts

Run each command from the same `Day 2` folder.

| PowerShell command | What to expect |
| --- | --- |
| `python .\Task3\bill_splitter.py` | Enter the same three valid inputs to compare the original calculation. |
| `python .\Task4\models.py` | The ticket summary is followed by a cricket run rate of 9.0 for 180 runs in 20 overs. |
| `python .\Task6\duplicates.py` | Each method prints `True` and then `False`. The timing results vary by machine. The nested loops may take a few seconds. |
| `python .\Task7\marks_report.py` | Enter a new subject and a whole-number score to see the revised report. |
| `python .\Task8\buggy.py` | For marks of 80, 70 and 90, the corrected script prints `Average: 80.0` and `Highest: 90`. |
