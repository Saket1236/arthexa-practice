# Function to calculate the total bill including tip
def total_with_tip(bill, tip):
    tip_amount = (bill * tip) / 100
    total = bill + tip_amount
    return total

# Function of calculating each person's share
def share_per_person(total, people):
    share = total / people
    return share

# Taking input 
bill = float(input("Enter bill amount: "))
tip = float(input("Enter tip percentage: "))
people = int(input("Enter number of people: "))

# Calling functions
total = total_with_tip(bill, tip)
share = share_per_person(total, people)

# Displaying the result
print("Total bill including tip:", total)
print("Amount per person:", share)