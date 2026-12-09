# multithreading = Used to perform multiple tasks concurrently (multitasking)
#                  Good for I/O bound tasks like reading files or fetching data from APIs
#                  threading.Thread(target=my_function)

# Let's say we have some chores to take care of, lets make separate methods to handle those

import threading
import time

def walk_dog():
    time.sleep(8)
    print("You finished walking the dog")

def take_out_trash():
    time.sleep(2)
    print("You took out the trash")

def get_mail():
    time.sleep(4)
    print("You got the mail")

# Just to simulate the fuctions taking inderterminate amount of time we will import the time module and use the time.sleep() built in function to make the method take a desired amount of time.

walk_dog() # When we call this we have to wait 8 seconds for the walk_dog() to finish then the next will start
take_out_trash()
get_mail()
# You finished walking the dog
# You took out the trash
# You got the mail

# When we call all this functions we have to wait an indeterminate amount of time as we don't know how much will be needed by a function to complete and this happens because we are running all the programs on the same thread. THE MAIN THREAD. My main python program.we have to complete these chores in order because they are all running on the same thread. We can use different threads for each one then they would work simultaneously at the same time using multithreading.

thread1 = threading.Thread(target=walk_dog)
thread1.start()

thread2 = threading.Thread(target=take_out_trash)
thread2.start()

thread3 = threading.Thread(target=get_mail)
thread3.start()

# Using these we are executing these functions concurrently, we are basically multitasking
# NOTE: The walk_dog() method finishes first follwed by take_out_trash() then get_mail()

# You took out the trash
# You got the mail
# You finished walking the dog