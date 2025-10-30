# exam_eligibility.py

# Program to check exam eligibility based on attendance and marks

print("=== Exam Eligibility Checker ===\n")

# Step 1: Get user input
student_name = input("Enter your name: ")
total_classes = int(input("Enter total number of classes held: "))
classes_attended = int(input("Enter number of classes you attended: "))

# Step 2: Calculate attendance percentage
attendance = (classes_attended / total_classes) * 100

# Step 3: Ask for average marks (optional)
marks = float(input("Enter your average marks (0-100): "))

# Step 4: Display details
print(f"\nStudent Name: {student_name}")
print(f"Attendance: {attendance:.2f}%")
print(f"Average Marks: {marks}")

# Step 5: Check eligibility conditions
if attendance >= 75 and marks >= 40:
    print("\n✅ You are **eligible** to take the exam. Good luck!")
elif attendance < 75 and marks >= 40:
    print("\n⚠️ You are **not eligible** due to low attendance.")
elif attendance >= 75 and marks < 40:
    print("\n⚠️ You are **not eligible** due to low marks.")
else:
    print("\n❌ You are **not eligible** for the exam (low attendance and marks).")

print("\n--- Program finished ---")
