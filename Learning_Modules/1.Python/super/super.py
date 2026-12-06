# super() = Is a function used in a child class to call methods from a parent class (superclass).
#           Allows you to extend the functionality of the parent class and of the inherited method.

# class Circle:
#     def __init__(self, color, filled, radius):
#         self.color=color
#         self.filled=filled
#         self.radius=radius

# class Triangle:
#     def __init__(self, color, filled, side):
#         self.color=color
#         self.filled=filled
#         self.side=side

# class Square:
#     def __init__(self, color, filled, width, height):
#         self.color=color
#         self.filled=filled
#         self.width-width
#         self.height=height


# In this case the color and the filled operations are repeating and in coding we often tend to reuse rather than repeating ourselves
# So we put the repeating items in a separate parent class (Shape)

class Shape:
    def __init__(self, color, is_filled):
        self.color=color
        self.is_filled=is_filled

    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")
        
class Circle(Shape):
    def __init__(self, color, is_filled, radius):
        super().__init__(color, is_filled)
        self.radius=radius

    # Method overloading
    def describe(self):
        super().describe() # Explicitly calling the parent's describe method during overloading using the super statement
        print(f"It is an Circle with an area of {3.14 * self.radius * self.radius} cm^2")

class Square(Shape):
    def __init__(self, color, is_filled, side):
        super().__init__(color, is_filled)
        self.side=side

    # Method Overloading
    def describe(self):
        super().describe() # Explicitly calling the parent's describe method during overloading using the super statement
        print(f"It is an Square with an area of {self.side * self.side} cm^2")

class Triangle(Shape):
    def __init__(self, color, is_filled, width, height):
        super().__init__(color, is_filled)
        self.width=width
        self.height=height

    # Method overloading
    def describe(self):
        super().describe() # Explicitly calling the parent's describe method during overloading using the super statement
        print(f"It is an Triangle with an area of {0.5 * self.width * self.height} cm^2")

# Objects
circle=Circle(color="Red", is_filled=True, radius=5)
square=Square(color="Blue", is_filled=True, side=6)
tri=Triangle(color="Green", is_filled=False, width=5, height=9)

print(circle.color, circle.is_filled, circle.radius)
print(square.color, square.is_filled, square.side)
print(tri.color, tri.is_filled, tri.width, tri.height)

circle.describe() # This call gets overloaded and the describe function inside the Circle class gets called
square.describe()
tri.describe()