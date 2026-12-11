# Garbage Collection
# So let's say we have defined some objects and it is not being used, so in that sense that object is actually eligible to be collected internally automatically.
# Python uses automatic garbage collection in most of the cases so the programmer no longer has to manage memory themselves.

# There are 2 ways to perform manual garbage collection:
#       1. Time Based: It is simple. Garbage collector is called after a fixed interval of time.
#       2. Event Based: Calls the garbage collector on event occurrence. Eg-when an user exits the application or when the
#                       application enter into an idle state.

# Strategies:
#       1. Reference Count
#       2. Generational Garbage Collection

import sys
a = "mystring"
print(sys.getrefcount(a))   # 4

# Reference	                                                                Count
# The variable a	                                                            1
# The constant stored in the code object (co_consts),
# because the literal "mystring" is part of the compiled code	                1
# The temporary reference created by passing a into getrefcount()	            1
# Other internal references,
# such as string interning, or the REPL/IDE environment	                        1

import gc

print(gc.get_threshold())   # (2000, 10, 10)

print(gc.get_count())   # (68,3,0)
# Run garbage collector
gc.collect()

print(gc.get_count())   # (0, 0, 0)