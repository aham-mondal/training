# @property = Decorator used to define a method as a property (it can be accessed like an attribute)\
#             Benefit: Add aditional logic when read, write, or delete attributes
#             Gives you getter, setter and deleter method

class Rectangle:
    def __init__(self, width, height):
        self._width = width     # _width denotes protected member
        self._height = height   # _height denotes protected member

    @property
    def width(self):
        return f"{self._width:0.2f} cm"

    @property
    def height(self):
        return f"{self._height:0.2f} cm"

    @width.setter
    def width(self, new_width):
        if new_width > 0:
            self._width=new_width
        else:
            print("Width must be greater than zero.")

    @height.setter
    def height(self, new_heigth):
        if new_heigth > 0:
            self._height=new_heigth
        else:
            print("Height must be greater than zero.")

    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted successfully.")

    @height.deleter
    def height(self):
        del self._height
        print("Height has been deleted successfully.")

rect = Rectangle(3, 4)

# print(rect.width)   # 3
# print(rect.height)  # 4

# GETTERS

# Let's say we want to display two decimal place after the width and the height and cm tag too after the numerical value.
# One way to do that is to use f-strings. Let's see how we do that using the @property

# To do that we have created 2 separate methods named 'width' and 'height' with the @property decorator. Now when we print width and height the associated function insid ethe method will also be displayed. And for that the member variables have to be private so we add an _ before the variable while initialiazing in the constructor.
# NOTE: We can access the private or protected element using this internal version but its not a good practice.
# print(rect._width)   # 3
# print(rect._height)  # 4

# If we want to access the private members properly we can do that using the getter methods created inside the class named width and height. (Refer to methods written inside the class Rectangle).
# So when we access the width and height we get the desired output.
print(rect.width)   # 3.00 cm
print(rect.height)  # 4.00 cm

# SETTERS

# Let's say now you want to set the values to those private variables, we can do that using setter methods with decorator @width.setter (refer to the code written above in the class Rectangle)
rect.width = 0      # Width must be greater than zero.
rect.height = -1    # Height must be greater than zero.
rect.width=10
rect.height=7

print(rect.width)   # 10.00 cm
print(rect.height)  # 7.00 cm

# DELETER

# Let's say now you want to delete the values to those private variables, we can do that using setter methods with decorator @width.deleter (refer to the code written above in the class Rectangle)
del rect.width      # Width has been deleted successfully.
del rect.height     # Height has been deleted successfully.