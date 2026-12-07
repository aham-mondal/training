# Polymorphism = Greek word that means to have many forms or faces, (Poly=Many & Morphe=Form)
#
#                TWO WAYS TO ACHIVE POLYMORPHISM
#                1. Inheritance=An object could be treated of the same type as a parent class
#                2. "Duck Typing"=Objects must have necessary attributes/methods

from abc import ABC, abstractmethod

class Shape:
    @abstractmethod # Preceding the abstract method area we add a decorator of abstract method
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius=radius

    def area(self): # As Circle inherits from Shape class so the abstract method will also have to implemented
        return 3.14 * self.radius ** 2

class Square(Shape):
    def __init__(self,side):
        self.side=side

    def area(self):
        return self.side ** 2

class Triangle(Shape):
    def __init__(self, base, height):
        self.base=base
        self.height=height

    def area(self):
        return 0.5 * self.base * self.height

# If we want to create a list of all the shapes.
# So what do they all have in common? They are all part of the Shape class so we can create a shapes list.

shapes=[Circle(4), Square(5), Triangle(6,7)]

# A circle, is a Circle() and a Shape() a part of both the classes so it has two forms or faces

for shape in shapes:
    print(f"{shape.area()} cm²")

print() # For a line gap
# Now if we want to create a class completely unrelated to shapes

# class Pizza:
#     def __init__(self, topping, radius):
#         self.topping=topping
#         self.radius=radius
# print(Pizza("Pepperoni", 15).area()) # AttributeError: 'Pizza' object has no attribute 'area'

# This happens because the Pizza class is a standalone class and has no connection to the shape class as it does not inherit from it.
# Now if we consider the Pizza as a circle and make it inherit the Circle class

class Pizza(Circle):
    def __init__(self, topping, radius):
        super().__init__(radius) 
        self.topping=topping
    # In this case, as Pizza now inherits from the Circle class, so without again initializing the radius we call the super methodto invoke the constructor of the parent class, and the radius gets initialized

shapes=[Circle(4), Square(5), Triangle(6,7), Pizza("Pepperoni", 15)]
for shape in shapes:
    print(f"{shape.area()} cm²") 

# This time it works without any attribute error as now the Pizza class inherits the Circle class which in turn inherits the Shape class so due to multilevel inheritance the abstract method area() in the Shapes class gets initialized in the Circle class which then is inherited by the Pizza class.

# So now pizza() obj has more than 2 forms, it is considered a Pizza, a Circle & a Shape.