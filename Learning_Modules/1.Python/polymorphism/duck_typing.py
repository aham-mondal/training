# Duck Typing = Another way to achieve polymorphism besides Inheritance
#               Object must have the minimum necessary attributes/methods
#               "If it looks like a ducl and quacks like a duck, IT MUST BE A DUCK."

class Animal:
    alive=True

class Dog(Animal):
    def speak(self):
        print("WOOF!")

class Cat(Animal):
    def speak(self):
        print("MEOW!")

# If we want to create a list how can we do that?
# We can see what is common betwwen the 2 classes i.e., both are members of the parent class Animal so be can create a list of animals

animals=[Dog(), Cat()]
for animal in animals:
    animal.speak()
# This for loop basically means Dog().speak() and Cat().speak()

# class Car nothing to with class Animal

# class Car:
#     def horn():
#         print("HONK!")

# animals=[Dog(), Cat(), Car()]
# for animal in animals:
#     pass
#     animal.speak() # Attribute error for Car() object as it has no relation to the Dog() or Cat() class and the speak() method

# Now if we change the horn() method in the Car class to speak() method then the code will work even though Car is completely unrelated to the Animal class and like the Dog and Cat does not even inherit the Animal class

# As Car has the minimum necessary methods so we can consider it as an Animal class

print() # For a line gap.

class Car:
    alive=False
    def speak(self):
        print("HONK!")

animals=[Dog(), Cat(), Car()]
for animal in animals:
    animal.speak()
    print(animal.alive)
    print()
    # attribute error as Car does not have the attribute alive, If i were to add that to Car then it would work fine.

# My Car class meets the minimum required necessary methods to consider it as an Animal class