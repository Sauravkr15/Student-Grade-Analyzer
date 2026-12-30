"""A beginner-friendly console application for student grade analysis."""

SUBJECTS = ["English", "Mathematics", "Science", "Computer", "Hindi"]
PASS_MARK = 33


def calculate_grade(average):
    """Return a letter grade based on the percentage."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= 33:
        return "E"
    return "F"


def get_marks(subject):
    """Ask again until a valid mark from 0 to 100 is entered."""
    while True:
        try:
            marks = float(input(f"Enter marks in {subject}: "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter valid numerical marks.")


def analyze_student(name, roll_no, marks):
    """Calculate a student's total, average, grade and result."""
    total = sum(marks.values())
    average = total / len(marks)
    status = "Pass" if all(mark >= PASS_MARK for mark in marks.values()) else "Fail"
    grade = calculate_grade(average) if status == "Pass" else "F"
    return {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade,
        "status": status,
    }


def display_report(student):
    print("\n" + "=" * 40)
    print("       STUDENT PERFORMANCE REPORT")
    print("=" * 40)
    print("Name:", student["name"])
    print("Roll Number:", student["roll_no"])
    print("-" * 40)
    for subject, marks in student["marks"].items():
        print(f"{subject:15}: {marks:g}")
    print("-" * 40)
    print(f"Total Marks: {student['total']:g} / {len(student['marks']) * 100}")
    print(f"Percentage: {student['average']:.2f}%")
    print("Grade:", student["grade"])
    print("Result:", student["status"])
    print("=" * 40)


def add_student(students):
    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()
    marks = {}
    for subject in SUBJECTS:
        marks[subject] = get_marks(subject)
    student = analyze_student(name, roll_no, marks)
    students.append(student)
    print("\nStudent record added successfully!")
    display_report(student)


def main():
    students = []
    while True:
        print("\n===== STUDENT GRADE ANALYZER =====")
        print("1. Add Student")
        print("2. View All Student Reports")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            if not students:
                print("No student records available.")
            for student in students:
                display_report(student)
        elif choice == "3":
            print("Thank you for using Grade Analyzer!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
