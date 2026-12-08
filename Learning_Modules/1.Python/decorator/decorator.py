# Decorator = A function that extends the behaviour of another function 
#             w/o modifying the base function
#             Pass the base function as an argument to the decorator

#             @add_sprinkles
#             @get_ice_cream("vanilla")

# Decorator function
def add_sprinkles(func):
    def wrapper():
        print("*You added sprinkles*")
        func()
    return wrapper

def add_fudge(func):
    def wrapper():
        print("*You added fudge*")
        func()
    return wrapper

# To add a decorator we need to add the name of the decorator function preceding the main method.
@add_sprinkles
@add_fudge
def get_ice_cream():
    print("Here is your ice cream")

get_ice_cream()

# We are decorating our base function of get_ice_cream with a decorator of add_sprinkles. We are not modifying the base function we are just extending it.

# We have a nested function of wrapper within our decorator. It is necessary to have it because if we were to remove the wrapper then without even calling the function get_ice_cream(), we will end up calling the function as soon as we apply the decorator befor ethe base method od get_ice_cream().
# We only want to execute the add_sprinkles code when we call the base function and not when we apply the decorator so it is necessary to keep the nested wrapper function inside the decorator add_sprinkles function.

# Lets say our function expects some input arguments in that case this version will not work.
# Refer to the next file. "decorators2.py"