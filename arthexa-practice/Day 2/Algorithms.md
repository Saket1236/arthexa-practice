Logical and Algorithmic Thinking

#### 1 ATM Withdrawal Algorithm ####

### Problem Statement ###

Withdraw money from an ATM after verifying the PIN, checking the account balance and ensuring that the withdrawal amount is a multiple of 100

### Input ###

- ATM PIN
- Account balance
- Withdrawal amount

### Pseudocode ###

START

1) Enter the ATM PIN.
2) IF the entered PIN is incorrect:
      Display "Invalid PIN".
      STOP.
3) Enter the withdrawal amount.
4) IF the amount is less than or equal to zero:
      Display "Invalid amount".
      STOP.
5) IF the amount is not a multiple of 100:
      Display "Enter an amount in multiples of 100".
      STOP.
6) IF the withdrawal amount is greater than the balance:
      Display "Insufficient balance".
      STOP.
7) Deduct the withdrawal amount from the balance
8) Dispense the money
9) Display "Transaction successful"
10) Display the remaining balance

STOP

### Dry Run

Assume the correct PIN is 1234

#### Case 1 - Correct PIN and Sufficient Balance

- Entered PIN = 1234
- Account Balance = 5000
- Withdrawal Amount = 2000
- PIN verification = Successful
- Amount validation = Successful
- Balance check = Successful
- Remaining Balance = 5000 - 2000 = 3000

Output: Transaction successful. Remaining balance is 3000

#### Case 2 - Incorrect PIN

- Entered PIN = 4321
- Account Balance = 5000
- PIN verification = Failed
- Transaction stopped

Output: Invalid PIN

#### Case 3 - Insufficient Balance

- Entered PIN = 1234
- Account Balance = 1000
- Withdrawal Amount = 2000
- PIN verification = Successful
- Amount validation = Successful
- Balance check = Failed

Output: Insufficient balance

### Programming Concepts Used ###

- Sequence: Entering PIN, entering amount and withdrawing money
- Selection: Checking PIN, withdrawal amount and balance
- Iteration: Not used because only one transaction is performed


#### 2 Finding the Second Largest Number ####

### Problem Statement ###
Find the second largest distinct number from a given list without sorting the list

### Input ##
[7, 3, 9, 5]

### Pseudocode ###

START

1) Take a list of numbers
2) Set largest to negative infinity
3) Set second_largest to negative infinity.
4) FOR each number in the list:
      IF number is greater than largest:
          second_largest = largest
          largest = number
      ELSE IF number is greater than second_largest
      AND number is smaller than largest:
          second_largest = number
5) IF second_largest is still negative infinity:
      Display "No second largest number"
6) ELSE:
      Display second_largest

STOP

### Dry run

 Number  Largest  Second Largest 
---------------------------------
 Start     -∞       -∞             
 7          7       -∞             
 3          7        3              
 9          9        7              
 5          9        7              

### Output ###

Second Largest Number = 7

### Programming Concepts used ###

- Sequence: Initializing variables and displaying the result
- Selection: Comparing numbers using IF and ELSE IF
- Iteration: Traversing each number using a FOR loop