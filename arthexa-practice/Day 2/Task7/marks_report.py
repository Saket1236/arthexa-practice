# Student Marks Report

# Dictionary containing subjects and marks

marks = {
    "Maths": 92,
    "Science": 78,
    "English": 64,
    "History": 45
}


# Function to calculate grade

def grade(score):

    if score >= 90:
        return "A"

    elif score >= 75:
        return "B"

    elif score >= 50:
        return "C"

    else:
        return "F"


# Function to display marks report

def display_report(marks):

    print("\nStudent Marks Report")
    print("------------------------------")

    print(f"{'Subject':<15}{'Marks':<10}{'Grade'}")

    for subject, score in marks.items():

        print(f"{subject:<15}{score:<10}{grade(score)}")

    # Calculate average marks

    average = sum(marks.values()) / len(marks)

    # Find highest scoring subject

    highest = max(marks, key=marks.get)

    print("------------------------------")

    print(f"Average Marks: {average:.2f}")
    print("Highest Subject:", highest)
    print("Highest Marks:", marks[highest])


# Function to add a new subject

def add_subject(marks):

    subject = input("\nEnter new subject: ").strip()

    if not subject:
        print("Subject name cannot be empty.")
        return

    if subject.lower() in [name.lower() for name in marks]:
        print("Subject already exists.")
        return

    try:
        score = int(input("Enter marks: "))

        if 0 <= score <= 100:

            marks[subject] = score

            print("Subject added successfully.")

            display_report(marks)

        else:
            print("Marks must be between 0 and 100.")

    except ValueError:
        print("Please enter valid whole-number marks.")


# Main function

def main():

    display_report(marks)

    add_subject(marks)


# Execute the program

if __name__ == "__main__":
    main()