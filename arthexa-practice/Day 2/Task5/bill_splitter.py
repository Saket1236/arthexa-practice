import math


# Calculate total bill including tip
def total_with_tip(bill, tip):
    tip_amount = (bill * tip) / 100
    return bill + tip_amount


# Calculate individual share
def share_per_person(total, people):
    return total / people


# Main function
def main():

    # Accept inputs
    bill_input = input("Enter bill amount: ").strip()
    tip_input = input("Enter tip percentage: ").strip()
    people_input = input("Enter number of people: ").strip()

    # Check empty inputs
    if not bill_input or not tip_input or not people_input:
        print("Error: Input cannot be empty.")
        return

    # Convert bill and tip into numbers
    try:
        bill = float(bill_input)
        tip = float(tip_input)

    except ValueError:
        print("Error: Enter a valid number.")
        return

    # Convert number of people into an integer
    try:
        people = int(people_input)

    except ValueError:
        print("Error: Enter a valid whole number.")
        return

    # Validate bill amount
    if not math.isfinite(bill) or bill <= 0:
        print("Error: Bill must be a finite number greater than zero.")
        return

    # Validate tip percentage
    if not 0 <= tip <= 100:
        print("Error: Tip must be between 0 and 100.")
        return

    # Validate number of people
    if people < 1:
        print("Error: People must be at least 1.")
        return

    # Calculate total and individual share
    total = total_with_tip(bill, tip)
    share = share_per_person(total, people)

    # Display results
    print(f"Total bill including tip: {total:.2f}")
    print(f"Amount per person: {share:.2f}")


# Execute the program
if __name__ == "__main__":
    main()