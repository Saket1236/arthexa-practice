# Canteen Bill Splitter

## 1 Problem Statement

A group of friends visits a canteen and wants to divide the total bill equally among themselves, including the tip
The objective is to calculate the amount each person needs to pay

## 2 Input

- Total bill amount
- Tip percentage
- Number of people

## 3 Output
The amount each person needs to pay, including the tip

## 4 Decomposition
The problem can be divided into smaller tasks:
- Accept the total bill amount
- Accept the tip percentage
- Accept the number of people
- Calculate the tip amount
- Add the tip to the original bill
- Divide the final bill by the number of people
- Display the amount per person

## 5 Formula

Tip Amount = (Bill Amount × Tip Percentage) / 100

Total Bill = Bill Amount + Tip Amount

Share Per Person = Total Bill / Number of People

## 6 Pseudocode
START
1. Enter the bill amount
2. Enter the tip percentage
3. Enter the number of people
4. Calculate the tip amount
5. Calculate the total bill including the tip
6. Divide the total bill by the number of people
7. Display the amount per person
STOP

## 7 Functions

### total_with_tip()

This function calculates the total bill after adding the tip amount

### share_per_person()

This function divides the total bill equally among all the people

## 8 Test cases
 Bill amount  Tip (%)  People  Expected share 
----------------------------------------------
  1200          10       4       330.00         
  000           5        5       210.00         
  600           0        3       200.00         

