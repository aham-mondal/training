# Example program of class and list of objects and how to use them

class Student:
    def __init__(self, name, age , marks):
        self.name=name
        self.age=age
        self.marks=marks

students=[]

n=int(input("How many students do you wanyt to enter? "))

for i in range(n):
    print(f"Enter details of student {i+1}")

    name=input("Enter name: ")
    age=int(input("Enter age: "))
    marks=int(input("Enter marks: "))

    student=Student(name, age, marks)
    students.append(student)

print("\nStudent Details:")

for student in students:
    print(f"Name: {student.name}, Age:{student.age}, Marks: {student.marks}")

# What if you don't know the number of inputs? Refer to file student2.py
