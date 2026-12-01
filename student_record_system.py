"""Console-based student record prototype for Unit 1."""

import math
from typing import List, Optional, TypedDict


class SubjectRecord(TypedDict):
    name: str
    mark: float


class StudentRecord(TypedDict):
    roll_number: str
    name: str
    department: str
    semester: int
    subjects: List[SubjectRecord]
    attendance: float


def calculate_average(marks: List[float]) -> float:
    """Return the arithmetic mean of marks, each of which must be 0–100."""
    if not marks:
        raise ValueError("At least one mark is required.")
    if any(not math.isfinite(mark) or mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Marks must be between 0 and 100.")
    return sum(marks) / len(marks)


def calculate_grade(average: float) -> str:
    """Map a percentage average to the project's grade scale."""
    if not math.isfinite(average) or average < 0 or average > 100:
        raise ValueError("Average must be between 0 and 100.")
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"


def find_student(
    records: List[StudentRecord], roll_number: str
) -> Optional[StudentRecord]:
    """Find a student by roll number, ignoring surrounding whitespace and case."""
    sought_roll_number = roll_number.strip().casefold()
    for record in records:
        if str(record["roll_number"]).strip().casefold() == sought_roll_number:
            return record
    return None


def read_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_positive_integer(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Enter a whole number greater than zero.")
            continue
        if value > 0:
            return value
        print("Enter a whole number greater than zero.")


def read_percentage(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Enter a number from 0 to 100.")
            continue
        if 0 <= value <= 100:
            return value
        print("Enter a number from 0 to 100.")


def add_student(records: List[StudentRecord]) -> None:
    print("\nAdd student")
    while True:
        roll_number = read_non_empty("Roll number: ")
        if find_student(records, roll_number) is None:
            break
        print("That roll number already exists. Enter a different one.")

    name = read_non_empty("Name: ")
    department = read_non_empty("Department: ")
    semester = read_positive_integer("Semester: ")
    subject_count = read_positive_integer("Number of subjects: ")

    subjects = []
    for subject_index in range(subject_count):
        print("Subject {0}".format(subject_index + 1))
        subject_name = read_non_empty("  Subject name: ")
        mark = read_percentage("  Mark (0-100): ")
        subjects.append({"name": subject_name, "mark": mark})

    attendance = read_percentage("Attendance percentage (0-100): ")
    records.append(
        {
            "roll_number": roll_number,
            "name": name,
            "department": department,
            "semester": semester,
            "subjects": subjects,
            "attendance": attendance,
        }
    )
    print("Student record added.")


def display_student(record: StudentRecord) -> None:
    subjects = record["subjects"]
    marks = [subject["mark"] for subject in subjects]
    average = calculate_average(marks)

    print("\nRoll number: {0}".format(record["roll_number"]))
    print("Name: {0}".format(record["name"]))
    print("Department: {0}".format(record["department"]))
    print("Semester: {0}".format(record["semester"]))
    print("Subjects and marks:")
    for subject in subjects:
        print("  {0}: {1:.2f}".format(subject["name"], subject["mark"]))
    print("Attendance: {0:.2f}%".format(record["attendance"]))
    print("Average: {0:.2f}".format(average))
    print("Grade: {0}".format(calculate_grade(average)))


def display_records(records: List[StudentRecord]) -> None:
    if not records:
        print("No student records are available.")
        return
    for record in records:
        display_student(record)


def search_student(records: List[StudentRecord]) -> None:
    roll_number = read_non_empty("Enter roll number to search: ")
    record = find_student(records, roll_number)
    if record is None:
        print("Student not found.")
        return
    display_student(record)


def calculate_student_result(records: List[StudentRecord]) -> None:
    roll_number = read_non_empty("Enter roll number: ")
    record = find_student(records, roll_number)
    if record is None:
        print("Student not found.")
        return
    subjects = record["subjects"]
    marks = [subject["mark"] for subject in subjects]
    average = calculate_average(marks)
    print("Average: {0:.2f}".format(average))
    print("Grade: {0}".format(calculate_grade(average)))


def main() -> None:
    records = []  # Records remain in memory only while the program is running.
    while True:
        print("\nStudent Record and Academic Management System")
        print("1. Add student")
        print("2. Display all records")
        print("3. Search student")
        print("4. Calculate average and grade")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_student(records)
        elif choice == "2":
            display_records(records)
        elif choice == "3":
            search_student(records)
        elif choice == "4":
            calculate_student_result(records)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
