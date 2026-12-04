from car import Car

car1 = Car("Mustang", 2020, "Black", False)
car2=Car("Corvette", 2025, "Blue", True)
car3=Car("Charger", 2022, "Yelllow", True)

# print(car3.model) # (.) is the attribute access operator
# print(car3.year)
# print(car3.color)
# print(car3.for_sale)

car1.drive()
car2.drive()
car3.drive()

car1.stop()
car2.stop()
car3.stop()

car1.describe()
car2.describe()
car3.describe()