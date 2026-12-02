# Full Name: Sheriene Escano
# Section: IV-BSIT C
# Activity Code: P7
# Date: December 3, 2026


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if isinstance(grade, bool) or not isinstance(grade, (int, float)):
            raise ValueError("Grade must be a number from 0 to 100.")
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be a number from 0 to 100.")
        self.__grade = grade

    def update_info(self, name, grade):
        # Validate the grade before changing the name.
        self.set_grade(grade)
        self.name = name

    def display_info(self):
        print(f"{self.student_id} | {self.name} | Grade: {self.get_grade():.2f}")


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
    juan = Student("2026-002", "Juan Cruz", 87)
    section.add_student(juan)
    section.add_student(Student("2026-003", "Mia Santos", 94))

    print("Before update:")
    juan.display_info()
    print("\nUpdating Juan's name and grade...")
    juan.update_info("Juan Dela Cruz", 92)

    try:
        juan.set_grade(105)
    except ValueError as error:
        print(f"Invalid grade rejected: {error}")

    print("\nUpdated section roster:")
    section.display_students()


if __name__ == "__main__":
    main()
