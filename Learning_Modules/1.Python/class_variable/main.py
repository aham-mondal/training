class Student:

    class_year=2021 # class variable
    num_students=0 # another class variable to keep track of the student count

    def __init__(self, name, age):
        # When you create several objects from the same class, Python needs a way to know which object's data you're working with.
        # self is that link.
        self.name=name
        self.age=age
        Student.num_students+=1 # class variables inside the constructor must always be accessed with the name of the class (Student in this case) 

student1=Student("Spongebob", 30)
student2=Student("Patrick", 35)
student3=Student("Squidward", 55)
student4=Student("Sandy", 27)

print(student1.name, student1.age)
print(student1.class_year) # Can be accessed using any of the obejcts of the class
print(student2.class_year) # As discusses above

# Although good practice is to access the class variable using the class name only and not by the objects created of the class.

print(Student.class_year) # Student is the class and accessing through it and not any instance of the class

print(f"Number of students are {Student.num_students}")

print(f"My graduating class of {Student.class_year} has {Student.num_students} students.")