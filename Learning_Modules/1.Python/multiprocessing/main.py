# Multiprocessing = is when we spawn multiple processess, so each process can have its own resources and memory unlike multithreading in which each share the same resources. 

# Multithreading for I/O bound tasks
# Multiprocessing for CPU bound tasks

from multiprocessing import Process
import time

def f(name):
    print("Hello ", name)
    time.sleep(1)
    print("After sleep ", name)

if __name__ == "__main__":
    process_list = []
    for name in ('John', 'Harry', 'Bob'):
        p = Process(target=f, args=(name,))
        p.start()
        process_list.append(p)

    for p in process_list:
        p.join()
    print("Done")


# COMMUNICATION BETWEEN PROCESSES

# Multiprocessing supports following two types of communication methods/channels between processes:
# -- pipes      -- Queues

# Pipes
# As the name suggests pipes behave like an actual pipe, like with 2 openings front and rear. We can put anything from one end and get the dat from the other end.

from multiprocessing import Process, Pipe
def myfunction(conn):
    conn.send(['Hi! I am Python!!'])
    conn.close()

if __name__ == "__main__":
    parent_conn, child_conn = Pipe() # Returns two conn object
    p = Process(target=myfunction, args=(child_conn,))
    p.start()
    print(parent_conn.recv())
    p.join()


# Queues
# We have a shared queue between all the processes, so we can use that queue from all those processes

import multiprocessing
def evenno(numbers, q):
    for n in numbers:
        if n % 2 == 0:
            q.put(n)
    q.put(None)  # sentinel: signals that there is no more data

if __name__ == "__main__":
    q = multiprocessing.Queue()
    p = multiprocessing.Process(target=evenno, args=(range(10), q))
    p.start()

    while True:
        item = q.get()
        if item is None:  # stop when the sentinel arrives
            break
        print(item)

    p.join() # join after the queue is drained, prevents a possible deadlock


# SYNCHRONIZATION BETWEEN PROCESSES

from multiprocessing import Process, Lock

# Lock: a synchronization tool. Only one process can hold it at a time, so other processes must wait their turn. This prevents processes from interfering with each other when using a shared resource (here, the console).

def f(lock, i):
    lock.acquire()          # take the lock (waits if another process has it)
    try:
        print('hello world', i)   # critical section: only one process runs this at a time
    finally:
        lock.release()      # always release, even if an error occurs, to avoid deadlock


# Process: creates a separate process with its own memory and interpreter.
# The __name__ guard is required so child processes don't re-run this block and spawn more processes.
if __name__ == "__main__":
    lock = Lock()           # one lock, shared by all child processes

    for num in range(10):
        # target = function to run, args = arguments passed to it
        # start() launches the process
        Process(target=f, args=(lock, num)).start()


# SHARING STATE BETWEEN PROCESSES

# We have Value and Array classes there which we can make use of. Lets say we are appending anything to thsi Array which can be used as it is from the other processes as well. So this behaves like an global Array

from multiprocessing import Process, Value, Array

# Processes have separate memory, so a normal variable changed in a child is NOT visible in the parent. Value and Array solve this by storing data in shared memory that all processes can read and write.

def f(n, a):
    n.value = 3.1415927          # change the shared number through .value
    for i in range(len(a)):
        a[i] = -a[i]             # modify the shared array in place

if __name__ == "__main__":
    # Value(typecode, initial_value): a single shared value
    # 'd' = double (float)
    num = Value('d', 0.0)

    # Array(typecode, initial_values): a shared fixed-size array
    # 'i' = signed integer
    arr = Array('i', range(10))

    p = Process(target=f, args=(num, arr))
    p.start()
    p.join()                     # wait so the child's changes are complete

    print(num.value)             # 3.1415927 (changed by the child)
    print(arr[:])                # [0, -1, -2, ..., -9] (changed by the child)


# EVENT SCHEDULER

import sched, time

# sched.scheduler(timefunc, delayfunc)
# timefunc  -> returns the current time (time.time)
# delayfunc -> how to wait until the next event is due (time.sleep)
s = sched.scheduler(time.time, time.sleep)

def print_time(a='default'):
    print("From print_time", time.time(), a)

def print_some_times():
    print(time.time())    # start time

    # enter(delay, priority, action, argument=(), kwargs={})
    # Schedules a function to run after a delay (in seconds) from now.
    # Nothing runs yet; events are only added to the queue.
    s.enter(10, 1, print_time)                              # uses default argument
    s.enter(5, 2, print_time, argument=('Positional',))     # args passed as a tuple
    s.enter(10, 1, print_time, kwargs={'a': 'Keyword'})     # args passed as a dict

    # run() starts processing the queue. It blocks until every event has executed.
    s.run()

    print(time.time())    # end time, about 10 seconds after the start

print_some_times()

# Useful Extras -->
# s.cancel(event): removes a scheduled event. enter() returns the event object, so save it if you may need to cancel it.
# s.run(blocking=False): runs only the events that are already due and returns immediately, which is handy inside your own loop.
# s.empty(): checks whether any events are left in the queue.


# SYNCHRONIZED QUEUE

# Let's say we are working on multiple producer consumer problem. We have a queue where there are lots of producers who are actually doing some processing and putting the data into that queue and there's a set of other processes which are like consumers that need to get that data. Let's say get that processed data and do the processing again. Let's consider thats stage one and stage two. Okay, then here we can use the synchronized queue. 

import threading, queue

# queue.Queue is a thread-safe (synchronized) FIFO queue.
# Locking is handled internally, so multiple producers and consumers
# can use it without extra locks.
q = queue.Queue()

def worker():                       # consumer
    while True:
        item = q.get()              # takes an item; blocks (waits) if the queue is empty
        print(f"Working on {item}")
        print(f"Finished {item}")
        q.task_done()               # tells the queue this item is fully processed

# daemon=True: the worker loops forever, so it must be a daemon thread,
# otherwise the program would never exit.
threading.Thread(target=worker, daemon=True).start()

# Producer side: put items into the queue
for item in range(5):
    q.put(item)                     # adds an item (waits if the queue is full)

# join() blocks until every item that was put has been marked with task_done()
q.join()
print("All work completed.")

# Key Concepts:
# 1.    Producer-consumer pattern: producers create data and put it in a queue, and consumers take it out and process it. The queue sits between them, so they don't need to know about each other or run at the same speed.
# 2.    Synchronized (thread-safe): queue.Queue handles locking internally, so there are no race conditions when many threads call put() and get().
# 3.    FIFO: first in, first out. Items come out in the order they went in.
# 4.    Blocking behavior:
#       i.  get() waits if the queue is empty.
#       ii. put() waits if the queue is full (only when maxsize is set).
# 5.    task_done() and join(): the queue keeps a count of unfinished tasks. put() increases it, task_done() decreases it, and join() waits until it reaches zero. Without task_done(), join() would wait forever.
# 6.    Daemon worker: an infinite-loop worker is usually a daemon, so it dies automatically when the main program ends.
# 7.    Multi-stage pipelines: the output of one stage's worker can be put() into a second queue that stage two's workers read from.

# Useful Extras -->
# queue.Queue(maxsize=n): limits the queue size, so fast producers can't flood memory.
# get(timeout=2) / get_nowait(): avoid waiting forever (raises queue.Empty).
# queue.LifoQueue: last in, first out (stack behavior).
# queue.PriorityQueue: lowest value comes out first.
# Threads vs processes: queue.Queue is for threads. For separate processes, use multiprocessing.Queue instead.