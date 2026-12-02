# Full Name: Sheriene Escano
# Section: IV-BSIT C
# Activity Code: P8
# Date: December 3, 2026


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"I'm {self.name}, and I'm {self.age} years old."


class Student(Person):
    def __init__(self, name, age, section):
        super().__init__(name, age)
        self.section = section

    def introduce(self):
        return f"{super().introduce()} I'm a student in {self.section}."


def main():
    person = Person("Alex Reyes", 25)
    student = Student("Ana Santos", 21, "IV-BSIT C")
    print(person.introduce())
    print(student.introduce())


if __name__ == "__main__":
    main()
