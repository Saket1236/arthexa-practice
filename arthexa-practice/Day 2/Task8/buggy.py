# Function to calculate average marks

def average_marks(marks):
    total = 0

    for m in marks:
        total += m

    return total / len(marks)


marks = [80, 70, 90]

print("Average:", average_marks(marks))
print("Highest:", max(marks))