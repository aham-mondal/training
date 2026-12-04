class Student:

    class_year=2026 # class variable

    def __init__(self, name, age):
        self.name=name
        self.age=age

student1=Student("Spongebob", 30)
student2=Student("Patrick", 35)

print(student1.name, student1.age)
print(student1.class_year) # Can be accessed using any of the obejcts of the class
print(student2.class_year) # As discusses above

# Although good practice is to access the class variable using the class name only and not by the objects created of the class.

print(Student.class_year) # Student is the class and accessing through it and not any instance of the class

