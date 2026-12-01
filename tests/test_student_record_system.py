import unittest

from student_record_system import calculate_average, calculate_grade, find_student


class CalculateAverageTests(unittest.TestCase):
    def test_calculates_average_for_multiple_marks(self):
        self.assertEqual(calculate_average([80, 90, 100]), 90)

    def test_rejects_empty_marks(self):
        with self.assertRaises(ValueError):
            calculate_average([])

    def test_accepts_boundary_marks(self):
        self.assertEqual(calculate_average([0, 100]), 50)

    def test_rejects_marks_outside_percentage_range(self):
        for marks in ([-1], [101], [float("nan")], [float("inf")]):
            with self.subTest(marks=marks):
                with self.assertRaises(ValueError):
                    calculate_average(marks)


class CalculateGradeTests(unittest.TestCase):
    def test_grade_boundaries(self):
        expected_grades = [
            (0, "F"),
            (49.99, "F"),
            (50, "D"),
            (60, "C"),
            (70, "B"),
            (80, "A"),
            (90, "A+"),
            (100, "A+"),
        ]
        for average, expected in expected_grades:
            with self.subTest(average=average):
                self.assertEqual(calculate_grade(average), expected)

    def test_rejects_average_outside_percentage_range(self):
        for average in (-0.01, 100.01, float("nan"), float("inf")):
            with self.subTest(average=average):
                with self.assertRaises(ValueError):
                    calculate_grade(average)


class FindStudentTests(unittest.TestCase):
    def setUp(self):
        self.records = [
            {"roll_number": "CS-01", "name": "Asha"},
            {"roll_number": "CS-02", "name": "Noor"},
        ]

    def test_finds_roll_number_without_case_or_whitespace_sensitivity(self):
        self.assertEqual(find_student(self.records, " cs-01 "), self.records[0])

    def test_ignores_whitespace_in_stored_roll_number(self):
        record = {"roll_number": " CS-01 ", "name": "Asha"}
        self.assertEqual(find_student([record], "cs-01"), record)

    def test_returns_none_when_record_does_not_exist(self):
        self.assertIsNone(find_student(self.records, "CS-99"))


if __name__ == "__main__":
    unittest.main()
