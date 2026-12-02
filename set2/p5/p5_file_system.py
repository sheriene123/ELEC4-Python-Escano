# Full Name: Sheriene Escano
# Section: IV-BSIT C
# Activity Code: P5
# Date: December 3, 2026

import csv
from pathlib import Path


STUDENTS_FILE = Path(__file__).with_name("students.txt")


def load_students():
    try:
        with open(STUDENTS_FILE, encoding="utf-8", newline="") as source:
            return list(csv.reader(source))
    except FileNotFoundError:
        return []


def read_average():
    while True:
        try:
            average = float(input("General average: ").strip())
            if 0 <= average <= 100:
                return f"{average:.2f}"
        except ValueError:
            pass
        print("Invalid average. Enter a number from 0 to 100.")


def read_required(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field is required.")


def add_student(students):
    student_id = read_required("Student ID: ")
    if any(record[0].casefold() == student_id.casefold() for record in students):
        print("Student ID already exists.")
        return

    name = read_required("Full name: ")
    section = read_required("Course/section: ")
    record = [student_id, name, section, read_average()]

    # Append one CSV record per line and keep the in-memory list in sync.
    try:
        with open(STUDENTS_FILE, "a", encoding="utf-8", newline="") as destination:
            csv.writer(destination).writerow(record)
    except OSError:
        print("Could not save the student record.")
        return

    students.append(record)
    print("Student record saved.")


def display_students(students):
    if not students:
        print("No student records yet.")
        return

    for student_id, name, section, average in students:
        print(f"{student_id} | {name} | {section} | Average: {average}")


def main():
    try:
        students = load_students()
    except (OSError, UnicodeError, csv.Error):
        print("Could not load students.txt.")
        return

    while True:
        print("\n===== Student Information File System =====")
        print("1. Add student")
        print("2. Display all students")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid menu choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
