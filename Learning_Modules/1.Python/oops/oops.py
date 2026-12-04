# introduction to the OOP using a car class

class Car:
    def __init__(self, model, year, color, for_sale):
        self.model=model
        self.year=year
        self.color=color
        self.for_sale=for_sale

car1 = Car("Mustang", 2020, "Black", False)
car2=Car("Corvette", 2025, "blue", True)

# print(car1)
# Gives the memory address where the object is located.

# print(car1.model) # . is the attribute access operator
# print(car1.year)
# print(car1.color)
# print(car1.for_sale)
# Mustang
# 2020
# Black
# False

# print(car2.model) # . is the attribute access operator
# print(car2.year)
# print(car2.color)
# print(car2.for_sale)
# Corvette
# 2025
# blue
# True

# Next refer to car.py