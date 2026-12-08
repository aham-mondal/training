# Decorator function
def add_sprinkles(func):
    def wrapper(*args, **kwargs):
        print("*You added sprinkles*")
        func(*args, **kwargs)
    return wrapper

def add_fudge(func):
    def wrapper(*args, **kwargs):
        print("*You added fudge*")
        func(*args, **kwargs)
    return wrapper

# To add a decorator we need to add the name of the decorator function preceding the main method.
@add_sprinkles
@add_fudge
def get_ice_cream(flav):
    print(f"Here is your {flav} ice cream")

get_ice_cream("Vanilla")
# *You add sprinkles*
# *You add fudge*
# Here is your Vanilla ice cream

# Here we are passing an argument to the function get_ice_cream() so inorder to make that work and make the code runnable we have to make the decorator functions to accept multiple arguments and keyword arguments using *args and **kwargs.