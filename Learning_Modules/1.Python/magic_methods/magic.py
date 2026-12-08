# Magic methods = Dunder methods (double underscore) __init__, __str__, __eq__
#                 They are automatically called by many of python's built in functions.
#                 They allow developers to define or customize the behaviour of objects.

# class Student:
#     def __init__(self,name, gpa): # Constructor method
#         self.name=name
#         self.gpa=gpa

#     def __str__(self):
#         return f"Name: {self.name} GPA: {self.gpa}"

#     def __eq__(self, other):
#         return self.name == other.name

#     def __gt__(self, other):
#         return self.gpa > other.gpa

# stud1 = Student("Spongebob", 3.2)
# stud2 = Student("Patrick", 2.0)

# print(stud1)
# print(stud1 == stud2)
# print(stud1 > stud2)


class Book:
    # Constructor method
    def __init__(self, title, author, num_pages):
        self.title=title
        self.author=author
        self.num_pages=num_pages

    # Refer to line 74 onwards
    def __str__(self):
        return f"'{self.title}' by {self.author}"

    # Refer to line 82 onwards
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author

    # Refer to line 92 onwards
    def __lt__(self, other):
        return self.num_pages < other.num_pages

    # Refer to line 99 onwards
    def __gt__(self, other):
        return self.num_pages > other.num_pages

    # Refer to line 103 onwards
    def __add__(self, other):
        return f"Total pages: {self.num_pages + other.num_pages}"

    # Refer to line 110 onwards
    def __contains__(self, item):
        return item in self.title or item in self.author

    # Refer to line 116 onwards
    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages
        else:
            return f"Key '{key}' was not found!"

book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
book2 = Book("Harry Potter", "J.K. Rowling", 223)
book3 = Book("The Lion, the Witch and the Wardrobe", "C.S. Lewis", 172)
book4 = Book("The Hobbit", "J.R.R. Tolkien", 450)

# What would happen if try to print the object directly in the console?
# print(book1)  We get the output as a memory address  # <__main__.Book object at 0x0000020B0F3786E0>

# Instead of returning a memory address we can customize this behaviour using the dunder method.
# See the updated new class Book containing the dunder __str__ 
print(book1)


# Let's print and check the '==' comparator using the two objects
# print(book1 == book2) # False

# Normally this gives us false as the objects are not the same
# But let's change the behaviour so that if the 2 objects are same then it would display True. 
# For that lets's create a 4th obj, with same title & author but different page no. as the version or font size maybe different.
# Next write the dunder method for it (__eq__)
print(book1 == book4) # True


# What if we do this (refer below line) and what does this even mean?
# print(book2 < book3) # TypeError: '<' not supported between instances of 'Book' and 'Book'

# We can customize this behaviour using the dunder method of __lt__ so that it display a justifiable result and not an error
# Next, let's add the def __lt__, dunder method
print(book3 < book2) # True

# We can do the same thing for the greater than function (added __gt__ dunder method)
print(book4 > book1) # True


# Let's see what happens if we try to add two Book objects together
# print(book2 + book3) # TypeError: unsupported operand type(s) for +: 'Book' and 'Book'

# To customize the defination we will add the dunder method called __add__
print(book2 + book3)


# Let's find the word lion within book3 for that we have write e statement like (lion in book3)
# Which gives an error (TypeError: argument of type book is not iterable)
# For doing that let's add another dunder method
print("Rowling" in book2) # True


# What if we want to search for key given an object using the index operator
# print(book1['title'])
# TypeError: 'Book' object is not subscriptable
# For that let's add the __getitem__ dunder method to customize the behaviour
print(book1['title'])           # The Hobbit
print(book2['author'])          # J.K. Rowling
print(book3['num_pages'])       # 172
print(book1['sbcbdcjanoi'])     # Key 'sbcbdcjanoi' was not found!
