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

rect = Rectangle(3, 4)

# print(rect.width)   # 3
# print(rect.height)  # 4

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