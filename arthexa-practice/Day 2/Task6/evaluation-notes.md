# Evaluating a Solution

## 1. Objective

The objective of this task is to compare two different algorithms for detecting duplicate elements in a list and evaluate their performance using execution time.

## 2. Problem Statement

Determine whether a given list contains duplicate elements using two different approaches.

## 3. Methods Used

### Method 1 - Nested Loops

This method compares each element with every element that comes after it in the list.

- Worst-case Time Complexity: O(n²)
- Space Complexity: O(1)

### Method 2 - Set

This method stores previously visited elements in a set and checks whether an element already exists.

- Average Time Complexity: O(n)
- Space Complexity: O(n)

## 4. Correctness Testing

| Input | Slow Method | Fast Method |
|-------|-------------|-------------|
| [1, 2, 3, 2] | True | True |
| [1, 2, 3] | False | False |

## 5. Execution Time Comparison

Execution time is measured using time.perf_counter().

| Input Size | Slow Method (s) | Fast Method (s) |
|------------|-----------------|-----------------|
| 5000       |  0.752580                | 0.001249                |
| 10000      | 2.671026                |0.000797                 |
| 20000      |8.752772                 |  0.002300               |

## 6. Observations

1. The set-based method is expected to execute faster than the nested loop method for large lists.

2. When the input size doubles, the work performed by the slow method increases approximately four times.

3. The fast method performs approximately twice as much work when the input size doubles.

## 7. Conclusion

The set-based approach is more suitable for large datasets when sufficient memory is available.

It reduces execution time by storing previously visited elements using additional memory.

## Execution

py -u "e:\Arthexa\arthexa-practice\Day2\Task6\duplicates.py"

Slow Method
True
False

Fast Method
True
False

Input Size: 5000
Slow Method: 0.752580 seconds
Fast Method: 0.001249 seconds

Input Size: 10000
Slow Method: 2.671026 seconds
Fast Method: 0.000797 seconds

Input Size: 20000
Slow Method: 8.752772 seconds
Fast Method: 0.002300 seconds
PS E:\Arthexa> 