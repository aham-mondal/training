# Exception = An event that interrupts the normal flow of a program
#             Ex. (ZeroDivisionError, TypeError, ValueError)
#             1.try (Try Some Code), 
#             2.except (Handle an Exception), 
#             3.finally (Do Some Clean up)

# 1 / 0         # ZeroDivisionError
# 1 + "1"       # TypeError: unsupported operand types for +: 'int' and 'str'
# int("Pizza")  # ValueError: invalid literal for int() with base 10: 'pizza' (incorrect typecasting)

# number = int(input("Enter a number: "))
# print(1 / number)

# The above code is considered a dangerous code as the user can enter anything, like 0 or "pizza" which can throw an error and the execution of the program can stop. We want to continue with the program running no matter what so let's try that here with these 2 lines of code.

try:
    number=int(input("Enter a number: "))
    print(f"1 / {number} = {1 / number}")
except ZeroDivisionError:
    print("The input should be greater than zero.")
except ValueError:
    print("The input should be only an INTEGER.")
finally:
    print("Running the finally block.")

# Check the above mentioned improved code to see how we are handling invlaid or wrong inputs from the user.

# What we can also do is catch all exceptions at once.
# NOTE: This is considered as a bad practice as it will catch all exceptions and so it is too broad clause. And it is good practice to tell the user what exactly gone wrong so the user has more information about what to rectify. We will only catch all exception as the last resort.

try:
    number=int(input("Enter a number: "))
    print(f"1 / {number} = {1 / number}")
except ZeroDivisionError:
    print("The input should be greater than zero.")
except ValueError:
    print("The input should be only an INTEGER.")
except Exception:
    print("Some Error Occured.")
finally:
    print("Running the finally block for cleanup.")

# This is the best practice

# There are many different types of Exceptions refer to the official PYTHON DOCUMENTATION for an extensive list.