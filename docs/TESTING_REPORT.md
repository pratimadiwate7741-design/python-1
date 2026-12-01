# Testing Report

## Test approach

The automated tests use Python's built-in `unittest` framework and cover
average calculation, grade boundaries, and roll-number lookup. Run them from
the project folder:

```text
python -m unittest discover -s tests -v
```

The interactive checks below are dry-run/manual scenarios. Record the actual
result and attach screenshots from your own run before submitting.

## Test cases

| ID | Type | Input / action | Expected result |
| --- | --- | --- | --- |
| T01 | Logical | Average of marks 80, 90, 100 | Average is 90 |
| T02 | Boundary | Average marks 0 and 100 | Average is 50 |
| T03 | Boundary | Calculate grade at 49.99, 50, 60, 70, 80, 90, 100 | F, D, C, B, A, A+, A+ respectively |
| T04 | Error handling | Calculate average with no marks | `ValueError` is raised by the calculation function |
| T05 | Error handling | Enter a mark below 0 or above 100 in the menu | Input is rejected and requested again |
| T06 | Functional | Add a student with two valid subjects and attendance | Confirmation appears and record is available in the current run |
| T07 | Functional | Add a second record using an existing roll number | Duplicate is rejected; a new roll number is requested |
| T08 | Functional | Search using a roll number with different letter case or outer spaces | Matching record is displayed |
| T09 | Functional | Search for a roll number that was not added | “Student not found.” is displayed |
| T10 | Boundary | Display records before adding any student | “No student records are available.” is displayed |
| T11 | Error handling | Enter text or a non-positive value for semester/subject count | Input is rejected and requested again |
| T12 | Functional | Select an unknown menu option, then select Exit | Invalid-option message appears; Exit displays “Goodbye.” |

## Dry-run example

For marks 72 and 88:

1. Sum the marks: 72 + 88 = 160.
2. Count the marks: 2.
3. Average: 160 / 2 = 80.
4. Grade: 80 meets the A boundary, so the grade is A.

## Result record

After running the tests and manual scenarios, fill in:

- Date and Python version:
- Automated test result:
- Manual tests passed / total:
- Defects found and corrections made:
- Screenshot filenames:
