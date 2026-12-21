# Debugging Log

## Objective

The objective of this task is to identify and fix syntax errors runtime errors and logic errors in a Python program.

## Bug 1 - Syntax Error

### Symptom

The program failed to execute and displayed SyntaxError: expected ':'.

### Cause

A colon was missing at the end of the function declaration.

### Fix

Added a colon after the function parameters.

- Incorrect: `def average_marks(marks)`
- Correct: `def average_marks(marks):`


## Bug 2 - Runtime Error

### Symptom

The program displayed a NameError while finding the highest marks.

### Cause

The variable `mark` was used instead of `marks`.

### Fix

Replaced the undefined variable with the correct variable name.

- Incorrect: `max(mark)`
- Correct: `max(marks)`


## Bug 3 - Logic Error

### Symptom

The program displayed an average of 30.0 instead of 80.0.

### Cause

The total variable was overwritten during every iteration instead of adding all the marks.

### Fix

Used the addition assignment operator to calculate the sum of all marks.

- Incorrect: `total = m`
- Correct: `total += m`


## Summary

| Error Type | Cause | Fix |
|------------|-------|-----|
| Syntax Error | Missing colon | Added colon |
| Runtime Error | Undefined variable | Corrected variable name |
| Logic Error | Incorrect summation | Used += operator |


## Final Output

Average: 80.0

Highest: 90
