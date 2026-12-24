# Arthexa Foundation Practice

I’m [Saket Kulthe](./about-me.md). This repository documents three days of my Arthexa internship training. I started with Python and PowerShell, built small programs, then used APIs, SQL and automated tests to explore how applications work.

[Foundation guide](./Arthexa%20Foundation%20Guide.pdf) · [All exercises](./arthexa-practice/) · [Commit history](https://github.com/Saket1236/arthexa-practice/commits/main/)

## Quick navigation

| Day | What I practised | Where to start |
| --- | --- | --- |
| [Day 1](#day-1) | Development setup and terminal commands | [PowerShell transcript](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/Steps_Sell_Execution.txt) |
| [Day 2](#day-2) | Problem solving, Python and debugging | [Algorithm timings](./arthexa-practice/Day%202/Task6/evaluation-notes.md) · [Debug log](./arthexa-practice/Day%202/Task8/debug-log.md) |
| [Day 3](#day-3) | APIs, SQLite, testing and system design | [API output](./arthexa-practice/Day%203/Task1/Output.txt) · [SQL queries](./arthexa-practice/Day%203/Task2/queries.sql) · [TripSutra design](./arthexa-practice/Day%203/Task4/system-design.md) |

**For a quick code review**, follow one program across two days. I wrote the [first bill splitter](./arthexa-practice/Day%202/Task3/bill_splitter.py), added [input validation](./arthexa-practice/Day%202/Task5/bill_splitter.py), then wrote [eight automated tests](./arthexa-practice/Day%203/Task3/test_bill_splitter.py). Try a bill of ₹1,200 with a 10% tip and four people. Each person owes ₹330. Now try zero people to see why the validation matters.

## Day 1

### Development setup and PowerShell

[Open Day 1](./arthexa-practice/Day%201/)

I checked which Python version was running and practised moving between folders in PowerShell. I learned how the current folder affects file paths and why paths containing spaces need quotes.

| Exercise | What I did | Files |
| --- | --- | --- |
| Environment setup | Checked my tools and ran a Python script that prints the interpreter version and a calculation. | [Setup checks](./arthexa-practice/Day%201/setup-check.txt) · [hello.py](./arthexa-practice/Day%201/hello.py) |
| Shell commands | Practised creating folders, copying files and listing their contents. | [Command reference](./arthexa-practice/Day%201/Shell_Commands_Practice/Commands.txt) · [Practice examples](./arthexa-practice/Day%201/Shell_Commands_Practice/Commands_Prac.txt) |
| File hunt | Recorded the commands so a reviewer can compare the steps with the resulting folders. | [Execution transcript](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/Steps_Sell_Execution.txt) · [Hunt folder](./arthexa-practice/Day%201/Shell_Commands_Practice/Practice%20of%20commands/hunt/) |

## Day 2

### Computational thinking and Python

[Open Day 2](./arthexa-practice/Day%202/)

I practised tracing an algorithm by hand before writing Python. Testing the same problem with different inputs helped me spot mistakes that produced a plausible answer without crashing.

| Task | What I did and learned | Files |
| --- | --- | --- |
| 1. Decomposition | Broke making chai into smaller tasks, identified repeated steps and wrote an ordered recipe. | [Chai exercise](./arthexa-practice/Day%202/ct-note.md) |
| 2. Algorithms | Traced an ATM withdrawal and tracked the two largest distinct numbers as I read a list. | [Pseudocode and dry runs](./arthexa-practice/Day%202/Algorithms.md) |
| 3. Functions | Split the canteen bill calculation into two functions so I could check the tip and each person’s share separately. | [Problem definition](./arthexa-practice/Day%202/Task3/problem-definition.md) · [First version](./arthexa-practice/Day%202/Task3/bill_splitter.py) |
| 4. Abstraction | Selected the fields needed for a train ticket and a cricket innings. I applied the same idea to a route map. | [Python models](./arthexa-practice/Day%202/Task4/models.py) · [Route map](./arthexa-practice/Day%202/Task4/Daily%20travel%20route.png) |
| 5. Error handling | Checked for invalid amounts, tips and group sizes before calculating a share. | [Updated version](./arthexa-practice/Day%202/Task5/bill_splitter.py) · [Error cases](./arthexa-practice/Day%202/Task5/error-table.md) |
| 6. Efficiency | Timed two ways to find duplicates. A set uses extra memory to avoid repeated comparisons. | [Python benchmark](./arthexa-practice/Day%202/Task6/duplicates.py) · [Recorded timings](./arthexa-practice/Day%202/Task6/evaluation-notes.md) |
| 7. Dictionaries | Used subject names as keys to calculate grades, find the average and identify the highest score. | [Marks report](./arthexa-practice/Day%202/Task7/marks_report.py) |
| 8. Debugging | Fixed three bugs. Changing `total = m` to `total += m` corrected the average from 30 to 80. | [Fixed script](./arthexa-practice/Day%202/Task8/buggy.py) · [Debug log](./arthexa-practice/Day%202/Task8/debug-log.md) |

**What the timing experiment showed.** On my run with 20,000 distinct integers, nested loops took 8.75 seconds and the set took 0.0023 seconds. Timings vary by machine.

<details>
<summary>View my daily travel route diagram</summary>

I kept the stops and their connections so the route is easy to follow without exact distances.

[![Daily travel route showing the sequence of stops](./arthexa-practice/Day%202/Task4/Daily%20travel%20route.png)](./arthexa-practice/Day%202/Task4/Daily%20travel%20route.png)

</details>

## Day 3

### APIs, databases, testing and system design

[Open Day 3](./arthexa-practice/Day%203/)

#### 1. HTTP requests and JSON

I used Postman and Python to compare a successful GitHub profile request with a missing user. The [saved output](./arthexa-practice/Day%203/Task1/Output.txt) shows that the script handled the 404 and continued to the Dog CEO API. I learned how to separate an HTTP error from a successful response before reading the JSON fields.

[API script](./arthexa-practice/Day%203/Task1/api_demo.py) · [API notes](./arthexa-practice/Day%203/Task1/api-notes.md) · [Original screenshots](./arthexa-practice/Day%203/Task1/postman%20ss/)

| GitHub profile found · HTTP 200 | User not found · HTTP 404 |
| --- | --- |
| [![Postman response for the octocat profile](./arthexa-practice/Day%203/Task1/postman%20ss/200.png)](./arthexa-practice/Day%203/Task1/postman%20ss/200.png) | [![Postman response for a missing GitHub user](./arthexa-practice/Day%203/Task1/postman%20ss/404.png)](./arthexa-practice/Day%203/Task1/postman%20ss/404.png) |

#### 2. SQLite library database

I linked books and members through a loans table. My five queries filter by author, count titles per author, find books published before 2000, sort by year and show who borrowed each book. The final query taught me how a JOIN turns stored IDs into readable names and titles.

[Database setup](./arthexa-practice/Day%203/Task2/library.py) · [Five SQL queries](./arthexa-practice/Day%203/Task2/queries.sql) · [SQLite database](./arthexa-practice/Day%203/Task2/library.db)

#### 3. Automated testing and code review

I wrote eight pytest cases for the validated Day 2 bill splitter. Four check the calculations. The other four simulate invalid input and check the messages printed by the program. I learned how to test an interactive script without typing every input by hand.

[Test suite](./arthexa-practice/Day%203/Task3/test_bill_splitter.py) · [Review checklist and comments](./arthexa-practice/Day%203/Task3/code-review.md)

#### 4. TripSutra system design

I traced a location request from the Flutter app through the Node.js backend to PostgreSQL. I documented where images and records live, then considered how caching and load balancing could help if traffic grew tenfold.

[Design notes and scaling proposal](./arthexa-practice/Day%203/Task4/system-design.md) · [Full-size diagram](./arthexa-practice/Day%203/Task4/TripSutra%20System%20Architecture.png)

[![TripSutra system architecture and data flow](./arthexa-practice/Day%203/Task4/TripSutra%20System%20Architecture.png)](./arthexa-practice/Day%203/Task4/TripSutra%20System%20Architecture.png)

## Run selected exercises

Start PowerShell in the repository root beside this README. The inner `arthexa-practice` folder contains the exercises. These commands use the Windows Python launcher. The API demo needs internet access.

```powershell
py ".\arthexa-practice\Day 1\hello.py"
py ".\arthexa-practice\Day 2\Task5\bill_splitter.py"
py ".\arthexa-practice\Day 3\Task1\api_demo.py"

# Run from Task2 so Python can find queries.sql.
Push-Location ".\arthexa-practice\Day 3\Task2"
py library.py
Pop-Location

# Install pytest once, then run the eight tests.
py -m pip install pytest
py -m pytest ".\arthexa-practice\Day 3\Task3\test_bill_splitter.py" -v
```

[Back to quick navigation](#quick-navigation)
