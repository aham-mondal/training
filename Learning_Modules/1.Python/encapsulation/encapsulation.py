# Encapsulation = Bundling data (variables) and the methods that work on that data inside one class, and controlling access to that data.

# WHY USE IT?
#   1. Protect data from accidental or invalid changes
#   2. Hide internal details (the user only needs to know "what", not "how")
#   3. Make code easier to change later without breaking other code
# NOTE: Python has no strict private/public keywords like Java. It uses NAMING CONVENTIONS instead.


# PART 1: THE THREE ACCESS LEVELS
#   name     -> public     : anyone can access it
#   _name    -> protected  : "please don't touch from outside"
#                            (just a convention, not enforced)
#   __name   -> private    : Python renames it internally so it is
#                            harder to access from outside
#                            (called "name mangling")

class Student:
    def __init__(self, name, age, marks):
        self.name = name        # public: free to use anywhere
        self._age = age         # protected: meant for use inside class/subclasses
        self.__marks = marks    # private: meant for use only inside this class

    # A normal method can access all three types of variables
    def show(self):
        print("Name:", self.name)
        print("Age:", self._age)
        print("Marks:", self.__marks)

s = Student("Riya", 20, 85)
s.show()

# Public: works normally
print(s.name)              # Riya

# Protected: works, but you SHOULD NOT do this (convention only)
print(s._age)              # 20

# Private: this gives an error
# print(s.__marks)         # AttributeError: no attribute '__marks'
# HOW PRIVATE REALLY WORKS (name mangling):
# Python renames __marks to _ClassName__marks behind the scenes.
# It's still reachable, but you should NEVER do this in real code.
print(s._Student__marks)   # 85  (works, but breaks the idea of encapsulation)


# PART 2: GETTER AND SETTER METHODS
# Since private data can't be accessed directly from outside,
# we provide methods to:
#   - GET (read) the value
#   - SET (change) the value, with checks if needed
# The advantage: we can add VALIDATION before changing data.

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance     # private: nobody can change it directly

    # Getter: lets outside code READ the balance
    def get_balance(self):
        return self.__balance

    # Setter-style methods: controlled ways to CHANGE the balance
    def deposit(self, amount):
        if amount > 0:                       # validation: no negative deposits
            self.__balance += amount
            print(f"Deposited {amount}")
        else:
            print("Deposit must be positive")

    def withdraw(self, amount):
        if amount > self.__balance:          # validation: can't overdraw
            print("Insufficient balance")
        elif amount <= 0:
            print("Withdrawal must be positive")
        else:
            self.__balance -= amount
            print(f"Withdrew {amount}")

acc = BankAccount("Sam", 1000)
print(acc.get_balance())   # 1000

acc.deposit(500)           # Deposited 500
acc.withdraw(2000)         # Insufficient balance
acc.deposit(-100)          # Deposit must be positive

# Without encapsulation, someone could do acc.balance = -99999
# With a private variable, they can't (the rules are enforced).


# PART 3: @property (THE PYTHONIC WAY)
# Writing get_x() and set_x() everywhere feels clunky.
# Python offers @property so you can use a method like a normal
# variable, while validation still runs behind the scenes.
#   @property         -> defines the GETTER  (obj.value)
#   @value.setter     -> defines the SETTER  (obj.value = 10)
# RULE: The setter's name must match the property's name.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age          # this calls the setter below, so validation runs

    # GETTER: runs when you READ person.age
    @property
    def age(self):
        return self.__age

    # SETTER: runs when you WRITE person.age = something
    @age.setter
    def age(self, value):
        if value < 0 or value > 120:
            print("Invalid age! Not updated.")
        else:
            self.__age = value


p = Person("Leo", 25)
print(p.age)       # 25   (looks like a variable, but calls the getter)

p.age = 30         # calls the setter, valid so it is updated
print(p.age)       # 30

p.age = -5         # calls the setter, invalid so it is rejected
print(p.age)       # still 30


# PART 4: READ-ONLY PROPERTY
# If you define @property but NO setter, the value becomes
# read-only. Good for data that should never be changed
# from outside (like an ID).

class Employee:
    def __init__(self, emp_id, name):
        self.__emp_id = emp_id
        self.name = name

    @property
    def emp_id(self):
        return self.__emp_id     # only a getter, no setter

e = Employee(101, "Maya")
print(e.emp_id)        # 101

# e.emp_id = 999       # AttributeError: can't set attribute (read-only)


# PART 5: PRIVATE METHODS
# Methods can be hidden too. A method starting with __ is meant
# for internal use only (helper logic the user doesn't need to see).

class Login:
    def __init__(self, username, password):
        self.username = username
        self.__password = self.__encrypt(password)   # internal use of private method

    # Private helper: hides HOW the password is processed
    def __encrypt(self, password):
        return password[::-1]       # fake "encryption" (just reverses the text)

    # Public method: the only thing the user needs to call
    def check_password(self, password):
        return self.__encrypt(password) == self.__password

user = Login("alex", "abc123")
print(user.check_password("abc123"))   # True
print(user.check_password("wrong"))    # False

# user.__encrypt("abc")   # AttributeError: private method, not accessible