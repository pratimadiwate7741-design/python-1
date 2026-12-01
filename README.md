# Student Record and Academic Management System

A beginner-friendly, console-based Python prototype for the Computational
Thinking and Basic Programming unit. It demonstrates input, variables,
lists and dictionaries, conditionals, loops, functions, validation, and
unit testing.

## Run the program

Requires Python 3.8 or later. From this folder, run:

```text
python student_record_system.py
```

The menu lets you add a student, display records, search by roll number, and
calculate an average and grade. Student records are kept in memory only and
are lost when the program exits; file or database storage is outside this
initial-version exercise.

## Run the tests

```text
python -m unittest discover -s tests -v
```

## Project materials

- [Project documentation](docs/PROJECT_DOCUMENTATION.md): problem statement,
  requirements, algorithms, flowcharts, pseudocode, and learning reflection
  prompts.
- [Testing report](docs/TESTING_REPORT.md): test cases, dry-run guidance, and
  evidence collection.
- `student_record_system.py`: runnable source code.
- `tests/test_student_record_system.py`: focused automated checks.

## Preparing the GitHub submission

1. Create a GitHub repository for the project.
2. Add this README, the Python source, tests, and `docs` folder.
3. Run the tests and the application locally before uploading.
4. Capture screenshots of the running menu, an added record, a search result,
   and the test output. Save genuine screenshots in a `screenshots` folder
   and link them in your submitted documentation.
5. Add your own learning reflection and any course-specific details before
   submitting. Do not include real student personal information in public
   screenshots or test data.
