class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

students = []

while True:
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    marks = int(input("Enter marks: "))

    student = Student(name, age, marks)
    students.append(student)

    choice = input("Do you want to add another student? (y/n): ")

    if choice.lower() != "y":
        break

print("\nAll Students:")

for student in students:
    print(f"Name: {student.name}, Age: {student.age}, Marks: {student.marks}")