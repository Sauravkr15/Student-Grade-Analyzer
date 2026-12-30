"""Run with: python -m unittest -v"""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from student_grade_analyzer import SUBJECTS, analyze_student, calculate_grade, get_marks, main


class GradeAnalyzerTests(unittest.TestCase):
    def test_grade_boundaries(self):
        for percentage, grade in [
            (100, "A+"), (90, "A+"), (89.99, "A"),
            (80, "A"), (79.99, "B"), (70, "B"),
            (69.99, "C"), (60, "C"), (59.99, "D"),
            (50, "D"), (49.99, "E"), (33, "E"),
            (32.99, "F"), (0, "F"),
        ]:
            with self.subTest(percentage=percentage):
                self.assertEqual(calculate_grade(percentage), grade)

    def test_total_average_and_grade(self):
        marks = dict(zip(SUBJECTS, [78, 92, 85, 95, 80]))
        student = analyze_student("Demo Student", "101", marks)
        self.assertEqual(student["total"], 430)
        self.assertEqual(student["average"], 86)
        self.assertEqual(student["grade"], "A")
        self.assertEqual(student["status"], "Pass")

    def test_one_failed_subject_overrides_good_average(self):
        marks = dict(zip(SUBJECTS, [32, 100, 100, 100, 100]))
        student = analyze_student("Demo Student", "102", marks)
        self.assertEqual(student["average"], 86.4)
        self.assertEqual(student["grade"], "F")
        self.assertEqual(student["status"], "Fail")

    def test_minimum_passing_marks(self):
        student = analyze_student("Demo Student", "103", dict.fromkeys(SUBJECTS, 33))
        self.assertEqual((student["grade"], student["status"]), ("E", "Pass"))

    def test_invalid_marks_then_decimal(self):
        with patch("builtins.input", side_effect=["abc", "-5", "101", "nan", "inf", "87.5"]):
            with redirect_stdout(io.StringIO()) as output:
                self.assertEqual(get_marks("English"), 87.5)
        self.assertIn("Please enter valid numerical marks.", output.getvalue())
        self.assertIn("Marks must be between 0 and 100.", output.getvalue())

    def test_zero_and_hundred_are_valid(self):
        with patch("builtins.input", side_effect=["0", "100"]):
            self.assertEqual(get_marks("English"), 0)
            self.assertEqual(get_marks("English"), 100)

    def test_menu_and_multiple_students(self):
        inputs = ["2", "9", "1", "Demo One", "101", "78", "92", "85", "95", "80",
                  "1", "Demo Two", "102", "32", "100", "100", "100", "100", "2", "3"]
        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(io.StringIO()) as output:
                main()
        report = output.getvalue()
        self.assertIn("No student records available.", report)
        self.assertIn("Invalid choice.", report)
        self.assertEqual(report.count("STUDENT PERFORMANCE REPORT"), 4)
        self.assertEqual(report.count("Name: Demo One"), 2)
        self.assertEqual(report.count("Name: Demo Two"), 2)
        self.assertIn("Result: Pass", report)
        self.assertIn("Result: Fail", report)
        self.assertIn("Thank you", report)


if __name__ == "__main__":
    unittest.main()
