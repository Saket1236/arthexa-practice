# Arthexa Foundation Practice

I’m [Saket Kulthe](./about-me.md), a B.E. Information Technology student. This repository documents my Arthexa internship exercises, from checking my Python environment and working in PowerShell to writing and testing algorithms by hand.

## Where to start

Open the [Arthexa Foundation Guide](./Arthexa%20Foundation%20Guide.pdf) for the assignments. My submissions are in the [arthexa-practice folder](./arthexa-practice/). For a quick review of my problem-solving approach, start with the [algorithm dry runs](./arthexa-practice/Day%202/Algorithms.md).

| Assignment | What to review |
| --- | --- |
| [Day 1](./arthexa-practice/Day%201/) | Check the installed tools, run a Python script and compare the PowerShell commands with the files they created. |
| [Day 2](./arthexa-practice/Day%202/) | Follow the steps for making chai, then review two problems that use conditions and loops. |

## Day 1 • Development setup and PowerShell

| File | What it shows |
| --- | --- |
| [setup-check.txt](./arthexa-practice/Day%201/setup-check.txt) | Version checks for Python, Git and VS Code on my Windows machine. |
| [hello.py](./arthexa-practice/Day%201/hello.py) | A Python script that prints a greeting, a branch message, the interpreter version and the result of adding 10 and 20. |
| [notes/A.txt](./arthexa-practice/notes/A.txt) | A sample greeting saved during command practice. The [notes folder](./arthexa-practice/notes/) sits alongside the day folders. |

### Shell exercise

In [Shell_Commands_Practice](./arthexa-practice/Day%201/Shell_Commands_Practice/), read [Commands_Prac.txt](./arthexa-practice/Day%201/Shell_Commands_Practice/Commands_Prac.txt) for explanations of commands such as `pwd`, `ls`, `cd` and `mkdir`. [Commands.txt](./arthexa-practice/Day%201/Shell_Commands_Practice/Commands.txt) shows the PowerShell session and its output.

The [Practice of commands](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/) folder contains a file-management exercise. Follow [Steps_Sell_Execution.txt](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/Steps_Sell_Execution.txt) to see how I built the folder structure. The paths in the transcript refer to my local Windows setup.

- [hunt/](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/hunt/) contains [start.txt](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/hunt/start.txt) and the [clues folder](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/hunt/clues/).
- [one.txt](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/hunt/clues/one.txt), [two.txt](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/hunt/clues/two.txt) and [three.txt](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/hunt/clues/three.txt) are practice files. These files and `start.txt` are empty. The exercise demonstrates file creation and copying, so the transcript is the best place to review the work.

## Day 2 • Computational thinking and algorithms

**Task 1 — [Making a cup of chai](./arthexa-practice/Day%202/ct-note.md)**

I break the process into smaller tasks, identify repeated steps and decide which details matter. I then turn the ingredients and instructions into an 18-step algorithm that produces one cup of chai.

**Task 2 — [Pseudocode and dry runs](./arthexa-practice/Day%202/Algorithms.md)**

| Problem | Approach | Example result |
| --- | --- | --- |
| ATM withdrawal | Check the PIN, withdrawal amount and available balance before approving a transaction. | A withdrawal of 2,000 against a balance of 1,000 returns “Insufficient balance”. |
| Second-largest distinct number | Track the two largest distinct values in one pass without sorting. | For `[7, 3, 9, 5]`, the answer is `7`. |

Both solutions are written in Markdown. The dry runs show how the decisions and variable values change step by step.

## Run the Python check

With Git and Python 3 installed, run these commands in PowerShell.

```powershell
git clone https://github.com/Saket1236/arthexa-practice.git
Set-Location .\arthexa-practice
python ".\arthexa-practice\Day 1\hello.py"
```

The first `arthexa-practice` is the cloned repository. The second is the folder that holds the exercises. If you already have the repository open at its root, run only the last command.

The script uses Python’s standard library. Look for your Python version and the final line `Calculation test: 30`.

[View the commit history](https://github.com/Saket1236/arthexa-practice/commits/main/) to follow my progress.
