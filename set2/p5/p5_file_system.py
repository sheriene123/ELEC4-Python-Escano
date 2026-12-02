# Full Name: Sheriene Escano
# Section: IV-BSIT C
# Activity Code: P5
# Date: December 3, 2026

import csv
from pathlib import Path
from tempfile import NamedTemporaryFile


STUDENTS_FILE = Path(__file__).with_name("students.txt")


def load_students():
    try:
        with open(STUDENTS_FILE, encoding="utf-8", newline="") as source:
            return list(csv.reader(source))
    except FileNotFoundError:
        return []


def read_average(current_average=None):
    prompt = "General average: " if current_average is None else f"General average [{current_average}]: "
    while True:
        value = input(prompt).strip()
        if not value and current_average is not None:
            return current_average
        try:
            average = float(value)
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
    if find_student(students, student_id) is not None:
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

    for record in students:
        display_student(record)


def display_student(record):
    student_id, name, section, average = record
    print(f"{student_id} | {name} | {section} | Average: {average}")


def find_student(students, student_id):
    for index, record in enumerate(students):
        if record[0].casefold() == student_id.casefold():
            return index
    return None


def search_student(students):
    student_id = read_required("Student ID to search: ")
    index = find_student(students, student_id)
    if index is None:
        print("Student not found.")
        return
    display_student(students[index])


def save_students(students):
    # Replace the original only after all updated records have been written.
    temporary_path = None
    try:
        with NamedTemporaryFile(dir=STUDENTS_FILE.parent, delete=False) as temporary:
            temporary_path = Path(temporary.name)
        with open(temporary_path, "w", encoding="utf-8", newline="") as destination:
            csv.writer(destination).writerows(students)
        temporary_path.replace(STUDENTS_FILE)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def update_student(students):
    student_id = read_required("Student ID to update: ")
    index = find_student(students, student_id)
    if index is None:
        print("Student not found.")
        return

    current_id, name, section, average = students[index]
    print("Press Enter to keep the current value.")
    name = input(f"Full name [{name}]: ").strip() or name
    section = input(f"Course/section [{section}]: ").strip() or section
    average = read_average(average)
    updated_records = students.copy()
    updated_records[index] = [current_id, name, section, average]

    try:
        save_students(updated_records)
    except OSError:
        print("Could not save the updated student record.")
        return
    students[index] = updated_records[index]
    print("Student record updated.")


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
        print("3. Search by student ID")
        print("4. Update student information")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid menu choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
