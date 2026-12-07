# Class Methods = Allow operations related to the class itself
#                 Take (cls) as the first parameter, which represents the class itself.

# (self) refers to any object created from the class
# (cls) meaning class refers to the class not any objects

# Instance methods = Best for operations in instances of the class (objects).
# Static methods = Best for utility functions that do not need access to class data.
# Class methods = best for class-level data or require access to the class itself.

class Student:
    count=0
    total_gpa=0
    def __init__(self, name, gpa):
        self.name=name
        self.gpa=gpa
        Student.count+=1
        Student.total_gpa+=gpa

    # INSTANCE METHOD
    def get_info(self):
        return f"{self.name} {self.gpa}"

    @classmethod # Class method decorator
    def get_count(cls):
        return f"Total number of students: {cls.count}"

    @classmethod # Class method decorator
    def total_gpa_count(cls):
        return f"Total GPA of all the students: {cls.total_gpa}"

    @classmethod 
    def get_average_gpa(cls):
        return f"Average GPA of all the students: {cls.total_gpa/cls.count: 0.2f}"

stud1=Student("Spongebob", 6.7)
stud2=Student("Patrick", 7.72)
stud3=Student("Sandy", 9.0)

print(Student.get_count())
print()
print(Student.total_gpa_count())
print()
print(Student.get_average_gpa())