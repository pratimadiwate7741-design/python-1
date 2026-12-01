# Student Record and Academic Management System

## 1. Problem statement

In an academic department, student details, subject marks, and attendance
need to be organized so that records can be found and academic results can
be reviewed accurately. Keeping this information in scattered notes makes
searching and calculating results slower and more error-prone.

This project is an initial console-based prototype for entering student
details, displaying and searching records, and calculating a marks average
and grade. It is an educational exercise in computational thinking and
structured programming, not a production student information system.

## 2. Scope and assumptions

- A record contains a unique roll number, name, department, semester, one or
  more subject names and marks, and an attendance percentage.
- Marks and attendance are percentages from 0 through 100, inclusive.
- Semester and subject count must be positive whole numbers.
- Each subject contributes equally to the arithmetic average.
- The grade scale used by this prototype is:

  | Average | Grade |
  | --- | --- |
  | 90–100 | A+ |
  | 80–less than 90 | A |
  | 70–less than 80 | B |
  | 60–less than 70 | C |
  | 50–less than 60 | D |
  | 0–less than 50 | F |

- Roll-number lookup ignores letter case and surrounding whitespace.
- Records exist only for the current run. Persistent storage, editing,
  deletion, login, and official grading policies are out of scope.

## 3. Requirements

### Functional requirements

1. Add a student record with validated details and one or more subject marks.
2. Display every stored student record, including average and grade.
3. Search for a student by roll number.
4. Calculate and display a student's average and grade.
5. Exit the application.
6. Reject duplicate roll numbers and invalid numeric ranges.

### Non-functional requirements

- **Simplicity:** use a clear text menu and beginner-level Python constructs.
- **Ease of use:** show prompts and explain invalid input so the user can retry.
- **Accuracy:** calculate the arithmetic mean from the entered subject marks
  and apply the documented grade boundaries.
- **Reliability:** handle empty fields, invalid numbers, missing records, and
  empty record lists without crashing.

## 4. Algorithms

### Add student

1. Ask for a roll number until it is non-empty and not already in the records.
2. Read non-empty name and department.
3. Read a positive semester number and subject count.
4. For each subject, read a non-empty name and a mark in the range 0–100.
5. Read attendance in the range 0–100.
6. Store the collected fields as one record and confirm success.

### Search record

1. Ask for the roll number.
2. Compare it with each stored roll number, ignoring case and outer spaces.
3. If a match exists, display that record with its average and grade.
4. Otherwise, display “Student not found.”

### Calculate grade

1. Check that the supplied average is between 0 and 100.
2. If the average is at least 90, return A+.
3. Otherwise, if it is at least 80, return A.
4. Otherwise, if it is at least 70, return B.
5. Otherwise, if it is at least 60, return C.
6. Otherwise, if it is at least 50, return D.
7. Otherwise, return F.

### Calculate average

1. Confirm that at least one mark was supplied.
2. Confirm every mark is between 0 and 100.
3. Add all marks and divide the sum by the number of marks.
4. Return the result.

### Display records

1. If there are no records, display an informative message.
2. Otherwise, for each record, display its personal/academic fields, subjects,
   attendance, average, and grade.

## 5. Flowcharts

The Mermaid diagrams below represent the required flowcharts. They can be
rendered by compatible Markdown viewers or redrawn by students using a
flowchart tool.

### Add student

```mermaid
flowchart TD
    A([Start]) --> B[/Enter roll number/]
    B --> C{Blank or duplicate?}
    C -- Yes --> D[Show error and request roll number again]
    D --> B
    C -- No --> E[/Enter name, department, semester and subject count/]
    E --> F{Details valid?}
    F -- No --> G[Show validation message and retry invalid field]
    G --> E
    F -- Yes --> H[/Enter each subject name and mark/]
    H --> I{All marks between 0 and 100?}
    I -- No --> J[Request invalid mark again]
    J --> H
    I -- Yes --> K[/Enter attendance from 0 to 100/]
    K --> L{Attendance valid?}
    L -- No --> M[Request attendance again]
    M --> K
    L -- Yes --> N[Store student record]
    N --> O[/Display confirmation/]
    O --> P([End])
```

### Search student

```mermaid
flowchart TD
    A([Start]) --> B[/Enter roll number/]
    B --> C[Compare against stored roll numbers]
    C --> D{Match found?}
    D -- Yes --> E[Display matching student and result]
    D -- No --> F[/Display Student not found/]
    E --> G([End])
    F --> G
```

### Grade calculation

```mermaid
flowchart TD
    A([Start]) --> B[/Receive average/]
    B --> C{Average outside 0 to 100?}
    C -- Yes --> D[/Report invalid average/]
    D --> H([End])
    C -- No --> E{Average >= 90?}
    E -- Yes --> I[Grade A+]
    E -- No --> J{Average >= 80?}
    J -- Yes --> K[Grade A]
    J -- No --> L{Average >= 70?}
    L -- Yes --> M[Grade B]
    L -- No --> N{Average >= 60?}
    N -- Yes --> O[Grade C]
    N -- No --> P{Average >= 50?}
    P -- Yes --> Q[Grade D]
    P -- No --> R[Grade F]
    I --> S[/Display grade/]
    K --> S
    M --> S
    O --> S
    Q --> S
    R --> S
    S --> H
```

### Display menu

```mermaid
flowchart TD
    A([Start]) --> B[Display menu options]
    B --> C[/Read choice/]
    C --> D{Choice?}
    D -- 1 --> E[Add student]
    D -- 2 --> F[Display all records]
    D -- 3 --> G[Search student]
    D -- 4 --> H[Calculate average and grade]
    D -- 5 --> I[Exit system]
    D -- Other --> J[/Display invalid option/]
    E --> K{Exit selected?}
    F --> K
    G --> K
    H --> K
    J --> K
    K -- No --> B
    K -- Yes --> L([End])
    I --> L
```

### Exit system

```mermaid
flowchart TD
    A([Start]) --> B[/User selects Exit/]
    B --> C[/Display Goodbye/]
    C --> D([End])
```

## 6. Pseudocode

### Add student

```text
PROCEDURE AddStudent(records)
    REPEAT
        INPUT rollNumber
        IF rollNumber is blank OR FindStudent(records, rollNumber) exists
            DISPLAY validation message
        END IF
    UNTIL rollNumber is non-empty and unique

    INPUT non-empty name and department
    INPUT positive semester and subjectCount
    CREATE empty subjects list
    FOR each subject from 1 to subjectCount
        INPUT non-empty subjectName
        INPUT mark from 0 to 100, repeating until valid
        ADD subjectName and mark to subjects
    END FOR
    INPUT attendance from 0 to 100, repeating until valid
    ADD all collected fields as a record to records
    DISPLAY confirmation
END PROCEDURE
```

### Search record

```text
FUNCTION FindStudent(records, rollNumber)
    FOR each record in records
        IF lowercase(trim(record.rollNumber)) equals lowercase(trim(rollNumber))
            RETURN record
        END IF
    END FOR
    RETURN NOT FOUND
END FUNCTION
```

### Grade calculation

```text
FUNCTION CalculateGrade(average)
    IF average is less than 0 OR greater than 100
        REPORT invalid average
    ELSE IF average >= 90
        RETURN "A+"
    ELSE IF average >= 80
        RETURN "A"
    ELSE IF average >= 70
        RETURN "B"
    ELSE IF average >= 60
        RETURN "C"
    ELSE IF average >= 50
        RETURN "D"
    ELSE
        RETURN "F"
    END IF
END FUNCTION
```

### Average calculation

```text
FUNCTION CalculateAverage(marks)
    IF marks is empty
        REPORT that at least one mark is required
    END IF
    IF any mark is less than 0 OR greater than 100
        REPORT invalid mark
    END IF
    RETURN sum(marks) / number of marks
END FUNCTION
```

### Display records

```text
PROCEDURE DisplayRecords(records)
    IF records is empty
        DISPLAY "No student records are available."
    ELSE
        FOR each record in records
            average = CalculateAverage(record.subject marks)
            grade = CalculateGrade(average)
            DISPLAY record details, subjects, attendance, average, and grade
        END FOR
    END IF
END PROCEDURE
```

### Menu and exit

```text
PROCEDURE Main
    CREATE empty records list
    REPEAT
        DISPLAY menu: Add, Display, Search, Calculate result, Exit
        INPUT choice
        IF choice is Add
            CALL AddStudent
        ELSE IF choice is Display
            CALL DisplayRecords
        ELSE IF choice is Search
            CALL SearchStudent
        ELSE IF choice is Calculate result
            FIND student and display average and grade, or not-found message
        ELSE IF choice is Exit
            DISPLAY "Goodbye."
        ELSE
            DISPLAY invalid-option message
        END IF
    UNTIL choice is Exit
END PROCEDURE
```

## 7. Source code

The runnable implementation is in `student_record_system.py`. It uses
functions for input validation, adding and finding records, calculating
results, displaying records, and controlling the menu. Run it from the
project folder with `python student_record_system.py`.

## 8. Screenshots

Add your own screenshots to a `screenshots` folder before submission. Suggested
evidence: the initial menu, a successfully added fictional student, a search
result with average and grade, and the automated test output. Do not present
mockups as screenshots of a running program or include real student data.

## 9. Learning reflection

Complete these prompts in your own words after running and testing the
program:

1. Which part of the problem was easiest to express as an algorithm, and why?
2. How did the flowcharts or pseudocode help before writing Python?
3. Which invalid input did you test, and how did the program respond?
4. What error did you encounter and how did you correct it?
5. What would you improve in a later version, while keeping this version
   simple?
