# Student Grade Analyzer Using Python

A beginner-friendly, menu-driven Python application developed as a Week 1 learning project. It calculates marks, percentage, grade and pass/fail status for multiple students.

## Features

- Enter a student's name, roll number and marks in five subjects.
- Calculate total marks out of 500 and percentage.
- Assign grades and check pass/fail status.
- Validate numeric marks between 0 and 100, including decimals.
- View reports for all students entered during the current session.

## Grading criteria

| Percentage | Grade |
| --- | --- |
| 90–100 | A+ |
| 80 to below 90 | A |
| 70 to below 80 | B |
| 60 to below 70 | C |
| 50 to below 60 | D |
| 33 to below 50 | E |
| Below 33 | F |

A student must score at least 33 in **every subject**. If any subject is below 33, the final result is Fail and the grade is F, regardless of the average.

## Getting started

Requirements: Python 3 (no external packages required).

Download or clone the repository, open the project folder in VS Code or a terminal, and run:

```bash
python student_grade_analyzer.py
```

Select 1 to add a student, 2 to view reports, or 3 to exit.

## Example result

Using fictional sample data:

```text
Name: Demo Student
Roll Number: 101
English        : 78
Mathematics    : 92
Science        : 85
Computer       : 95
Hindi          : 80
Total Marks: 430 / 500
Percentage: 86.00%
Grade: A
Result: Pass
```

See `sample_output.txt` for a full terminal run.

## Project structure

```text
Student-Grade-Analyzer/
├── student_grade_analyzer.py
├── test_student_grade_analyzer.py
├── sample_output.txt
├── README.md
└── .gitignore
```

## Testing

Run the automated tests with Python's built-in unittest module:

```bash
python -m unittest -v
```

The tests cover grade thresholds, totals and averages, passing at exactly 33, failure in a single subject, invalid marks, and the menu with multiple students.

## Concepts practiced

Variables, strings, numeric types, dictionaries, lists, loops, conditional statements, functions, exception handling and basic unit testing.

## Limitations

This is a console application. Student records are stored in memory and are cleared when the application exits. No database or permanent storage is included.
