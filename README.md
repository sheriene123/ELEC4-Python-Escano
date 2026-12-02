# ELEC4-Python-Escano

- **Full Name:** Sheriene Mae Escano
- **Section:** IV-BSIT C
- **Course:** ELEC 4 - Python Programming

## Activities

| Activity | Description | Folder |
|---|---|---|
| P1 - Student Grade Calculator | Menu-driven functions for grade averages and results | [set1/p1](set1/p1) |
| P2 - Custom Student Module | Reusable grade utilities and built-in module usage | [set1/p2](set1/p2) |
| P3 - Student Record Manager | Add, remove, search, and display student names | [set1/p3](set1/p3) |
| P4 - Safe Menu Program | Divide numbers and read text files with error handling | [set1/p4](set1/p4) |

## How to Run

```powershell
python set1/p1/p1_grade_calculator.py
python set1/p2/p2_main.py
python set1/p3/p3_record_manager.py
python set1/p4/p4_exceptions.py
python set2/p5/p5_file_system.py
python set2/p6/p6_recursion.py
python set2/p7/p7_classes.py
python set2/p8/p8_inheritance.py
```

## P1 Run Summary

The sample run uses grades 85 and 90. The average is 87.50, the highest
grade is 90.00, the lowest grade is 85.00, and the status is PASSED.

![P1 terminal output showing the grade results](set1/p1/screenshots/p1-sample-run.png)

## P2 Run Summary

P2 uses the custom `student_utils` module and the built-in `datetime` module.
It validates entered grades and displays the average, highest grade, lowest grade,
and pass/fail status together with the report generation date and time.

![P2 terminal output showing the grade report and timestamp](set1/p2/screenshots/p2-sample-run.png)

## P3 Sample Run

![P3 terminal output showing successful adds and duplicate prevention](set1/p3/screenshots/p3-add-duplicate.png)

![P3 terminal output showing the alphabetical list, removal, and updated count](set1/p3/screenshots/p3-display-remove.png)

![P3 terminal output showing a partial search for reyes](set1/p3/screenshots/p3-partial-search.png)

## P4 Error Handling

![P4 terminal output for invalid numeric input](set1/p4/screenshots/p4-invalid-number.png)

![P4 terminal output for division by zero](set1/p4/screenshots/p4-division-by-zero.png)

![P4 terminal output for a missing file](set1/p4/screenshots/p4-file-not-found.png)

![P4 terminal output for an invalid menu choice](set1/p4/screenshots/p4-invalid-menu-choice.png)

## P5 - Student Information File System

[P5 activity folder](set2/p5) contains the menu-driven student record manager and its sample `students.txt` file.

![P5 terminal output showing saved student records](set2/p5/screenshots/p5-records-saved.png)

![P5 terminal output showing the records after restarting](set2/p5/screenshots/p5-records-reloaded.png)

![P5 terminal output showing a successful record update](set2/p5/screenshots/p5-record-updated.png)

![P5 terminal output showing the updated record found by student ID](set2/p5/screenshots/p5-search-result.png)

## P6 - Recursion Toolkit

The [P6 activity](set2/p6) demonstrates recursive factorial, Fibonacci, summation, and list search.

![P6 terminal output showing all four recursion operations](set2/p6/screenshots/p6-recursion-demo.png)

## P7 - Student Management System with Classes

The [P7 activity](set2/p7) models students, subjects, and sections and validates updates to private grades.

![P7 terminal output showing the student update, rejected grade, and final roster](set2/p7/screenshots/p7-student-management-demo.png)

## P8 - Inheritance and Polymorphism

The [P8 activity](set2/p8) demonstrates how students and teachers inherit from `Person` and provide their own versions of `introduce()`.

![P8 terminal output showing distinct introductions for Person, Student, and Teacher](set2/p8/screenshots/p8-inheritance-demo.png)
