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


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        return f"{super().introduce()} I teach {self.subject}."


def main():
    person = Person("Alex Reyes", 25)
    student = Student("Ana Santos", 21, "IV-BSIT C")
    teacher = Teacher("Marco Cruz", 34, "Python Programming")
    people = [person, student, teacher]
    for member in people:
        print(member.introduce())


if __name__ == "__main__":
    main()


# Student and Teacher inherit the name and age attributes from Person.
# Both child classes call the parent constructor with super().
# The loop demonstrates polymorphism by calling introduce() on each object.
# Python runs the version of introduce() defined by that object's class.
