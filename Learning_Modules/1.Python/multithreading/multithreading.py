# Concurrency is about dealing with many things at once.
# Parallelism is about doing many things at once.


# multithreading = Used to perform multiple tasks concurrently (multitasking)
#                  Good for I/O bound tasks like reading files or fetching data from APIs
#                  threading.Thread(target=my_function)

# Multithreading allows us to break down a process into multiple sub-tasks and run these tasks simultaneously. This improves application speed and performance.

# Let's say we have some chores to take care of, lets make separate methods to handle those

import threading
import time

def walk_dog():
    time.sleep(3)
    print("You finished walking the dog")

def take_out_trash():
    time.sleep(2)
    print("You took out the trash")

def get_mail():
    time.sleep(1)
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
# You took out the trash
# You got the mail
# You finished walking the dog

# print("All Chores are done.")

# Using these we are executing these functions concurrently, we are basically multitasking
# NOTE: The walk_dog() method finishes first follwed by take_out_trash() then get_mail()

# NOTE: Check the order in which the tasks have been completed while using threads. This is because while using multithreading the processes became independent of each other so the process with the lowest time completes first followed by the others.

# In the current scenario the "All chores are done." will be displayed first as the methods are running on a separate thread, so the print statement on the main thread will be executed first. To solve this follow the below steps using .join(). What .join() basically does that it pauses the main process until and unless the activity in the particular thread is completed.

thread1.join()
thread2.join()
thread3.join()
print("All Chores are done.")

# When the functions we pass to the thread has parameters then we have to write the following code and the parameters are sent to the thread in form of a tuple in case of single argument we use just a comma(,)

# thread1 = threading.Thread(target=walk_dog, args=("Scooby",))


# MAIN THREAD = It is the thread from where the execution of the program starts.
# Method/Statement to check the name of the current thread name: 
#               print(threading.current_thread().name)


# DAEMON THREAD = While a regular thread blocks the main program to exit if they are not dead. A daemon thread runs without blocking the main program from exiting. And when main program exits, associated daemon threads are killed too.

# Creating a thread function
def thread_1():
    for i in range(5):
        print("This is non-daemon thread")
        time.sleep(2)

# Creating a thread T
if __name__ == "__main__":
    T = threading.Thread(target=thread_1)

    # Starting of thread T
    T.start()

    # Main thread stop execution till 5 secs.
    time.sleep(5)
    print("Main thread end.")

# This is non-daemon thread
# This is non-daemon thread
# This is non-daemon thread
# Main thread end.
# This is non-daemon thread
# This is non-daemon thread
print() # Line gap.
# From the output we can see that the T thread continues even after the main thread has been completely executed and waits for the T thread to complete the execution before terminating the entire process.

# Let's try this using the daemon method
# Creating a thread function
def thread_1():
    for i in range(5):
        print("This is Daemon thread")
        time.sleep(2)

# Creating a thread T
if __name__ == "__main__":
    T = threading.Thread(target=thread_1)

    # Starting of thread T and setting daemon thread as true
    T.daemon = True
    T.start()

    # Main thread stop execution till 5 secs.
    time.sleep(5)
    print("Main thread end.")


# RACE CONDITION = It can occur when two or more threads access a same piece of data or resource.

# Thread Synchronization (Methods): lock, rlock, event, semaphore, condition, barrier
# Lock = The idea is that when a thread wants access to a specific resource, it acquires a lock for that resource. Once a thread locks a particular resource, no other thread can access it until the lock is released.
# It has 2 methods: acquire() = change state to lock and block execution till release() method is called. 
#                   release() = set state to unlock. can be called by any thread. if release() is called in an unlocked state, a RunTimeError is raised.


# DEADLOCK (Dining Philosophers' Problem) (Research and go through)
# deadlock happens when all the philosophers are hungry and want to eat so each of them pick up a chopstick on their left, so now each of them has a single chopstick and everyone is waiting for the other philosophers to finish and release the chopstick so they can eat. This is a deadlock situation where every process is waiting for the other process to complete and all of the processess comes to a standstill.


# Some important methods to keep in mind...
# threading.active_count()
# .is_alive()
# .native_id()
# .run()
# . getName()
# threading.enumerate() [details of all the active threads]