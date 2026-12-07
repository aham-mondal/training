# Static methods = A methods that belong to a class rather than any object from that class (instance)
#                  Usually used for general utility purpose

# Instance methods = Best for operations on instances of the class (objects)
# Static methods = Best for utility functions that do not need access to class data

class Employee:
    def __init__(self, name, position):
        self.name=name
        self.position=position

    def get_info(self):
        return f"{self.name} = {self.position}"

    @staticmethod # Decorator
    def is_valid_position(position):
    # Self is not needed as the first argument as we are not working with any objects creatred from the class
        valid_positions=["Manager", "Cashier", "Cook", "Janitor"]
        return position in valid_positions # Returns boolean value

# To access the static method we use the name of the class rather than the object created of the class
print(Employee.is_valid_position("Cook"))               # True
print(Employee.is_valid_position("Rocket Scientist"))   # False

employee1=Employee("Eugene", "Manager")
employee2=Employee("Squidward", "Cashier")
employee3=Employee("Spongebob", "Cook")

# For instance method you access an object then call the instance method
print(employee1.get_info())
print(employee2.get_info())
print(employee3.get_info())