# Step 1: Create a dictionary with student names and marks
student_marks = {
    "Ram": 85,
    "Shyam": 92,
    "syeed": 78,
    "Vedh": 88,
    "bharv": 95
}

# Step 2: Ask the user to input a student's name
student_name = input("Enter the student's name: ")

# Step 3 & 4: Retrieve and display marks or show not found message
if student_name in student_marks:
    print(f"{student_name}'s marks: {student_marks[student_name]}")
else:
    print(f"No record found for student '{student_name}'.")
