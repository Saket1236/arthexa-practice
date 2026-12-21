# Error Handling - Canteen Bill Splitter

## 1. Objective

The objective is to identify possible errors in the existing bill splitter program and handle them using input validation and exception handling.

## 2. Possible Error Scenarios

| No. | Scenario | Current Behaviour | Expected Behaviour |
|-----|----------|-------------------|--------------------|
| 1 | Zero people | ZeroDivisionError | People must be at least 1 |
| 2 | Negative bill | Calculates a negative amount | Bill must be greater than zero |
| 3 | Negative tip | Reduces the total bill | Tip must be between 0 and 100 |
| 4 | Tip of 500% | Calculates an excessive amount | Tip must be between 0 and 100 |
| 5 | Text instead of bill | ValueError | Enter a valid number |
| 6 | Empty bill input | ValueError | Input cannot be empty |
| 7 | Negative people | Calculates a negative share | People must be at least 1 |
| 8 | Decimal number of people | ValueError | Enter a valid whole number |

## 3. Error Handling Techniques

- Used try and except to handle invalid inputs.
- Used if conditions to validate numerical values.
- Checked for empty inputs.
- Prevented division by zero.
- Restricted the tip percentage between 0 and 100.
- Displayed meaningful error messages.

## 4. Test Results After Implementation

| No. | Test Scenario | Actual Result | Status |
|-----|---------------|---------------|--------|
| 1 | Zero people |Rise error |Pass |
| 2 | Negative bill |No negavtive input |Pass |
| 3 | Negative tip |Tip must be from 0 to 100 |Pass |
| 4 | Excessive tip |-||- |Pass |
| 5 | Text input |Invalid input |Pass |
| 6 | Empty input |Input cannot be empty |Pass |
| 7 | Negative people |At least 1 |Pass |
| 8 | Decimal people |Need valid whole no. |Pass |

## 5. Conclusion

This task demonstrates how input validation and exception handling can prevent unexpected errors and improve the reliability of a program.



# Execution

PS E:\Arthexa> py -u "e:\Arthexa\arthexa-practice\Day 2\Task5\bill_splitter.py"
Enter bill amount: 500
Enter tip percentage: 10
Enter number of people: 5
Total bill including tip: 550.00
Amount per person: 110.00
PS E:\Arthexa> py -u "e:\Arthexa\arthexa-practice\Day 2\Task5\bill_splitter.py"
Enter bill amount: 500
Enter tip percentage: 10
Enter number of people: 0
Error: People must be at least 1.
PS E:\Arthexa> py -u "e:\Arthexa\arthexa-practice\Day 2\Task5\bill_splitter.py"
Enter bill amount: -1200
Enter tip percentage: 5
Enter number of people: 12
Error: Bill must be a finite number greater than zero.
PS E:\Arthexa> py -u "e:\Arthexa\arthexa-practice\Day 2\Task5\bill_splitter.py"
Enter bill amount: 100
Enter tip percentage: -10
Enter number of people: 45
Error: Tip must be between 0 and 100.
PS E:\Arthexa> py -u "e:\Arthexa\arthexa-practice\Day 2\Task5\bill_splitter.py"
Enter bill amount: 100
Enter tip percentage: 110
Enter number of people: 2 
Error: Tip must be between 0 and 100.
PS E:\Arthexa> py -u "e:\Arthexa\arthexa-practice\Day 2\Task5\bill_splitter.py"
Enter bill amount: efe
Enter tip percentage: 31
Enter number of people: ef
Error: Enter a valid number.
PS E:\Arthexa> py -u "e:\Arthexa\arthexa-practice\Day 2\Task5\bill_splitter.py"
Enter bill amount:     
Enter tip percentage: 
Enter number of people: 
Error: Input cannot be empty.
PS E:\Arthexa> py -u "e:\Arthexa\arthexa-practice\Day 2\Task5\bill_splitter.py"
Enter bill amount: 1220
Enter tip percentage: 5
Enter number of people: -2
Error: People must be at least 1.
PS E:\Arthexa> py -u "e:\Arthexa\arthexa-practice\Day 2\Task5\bill_splitter.py"
Enter bill amount: 1000
Enter tip percentage: 5
Enter number of people: 1.2
Error: Enter a valid whole number.
PS E:\Arthexa> 


## Keyword	and Purpose
try- Contains code that might generate an error
except-	Handles the generated error
else-	Executes if no exception occurs
finally-	Executes whether an exception occurs or not
raise-	Manually generates an exception