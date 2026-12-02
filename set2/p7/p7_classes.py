# Full Name: Sheriene Escano
# Section: IV-BSIT C
# Activity Code: P7
# Date: December 3, 2026


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def display_info(self):
        print(f"{self.student_id} | {self.name} | Grade: {self.grade:.2f}")


class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title


class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"Section: {self.name}")
        print(f"Subject: {self.subject.code} - {self.subject.title}")
        for student in self.students:
            student.display_info()


def main():
    subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BSIT C", subject)
    section.add_student(Student("2026-001", "Ana Reyes", 91))
    section.add_student(Student("2026-002", "Juan Cruz", 87))
    section.add_student(Student("2026-003", "Mia Santos", 94))
    section.display_students()


if __name__ == "__main__":
    main()
