# Python File Detection

# To work with files in python we first have to detect a file before reading or writing in it. 
# And to do that we need to import the OS module first
import os

file_path = "test.txt" # use the file_path variable for convinience
# We can either use relative file path or absolute file path.

if os.path.exists(file_path):
    # This means that from the OS module we are accessing the path and using the built in exists function we are checking that it the file path that we have stored exists or not. This returns a boolean value (True/False).
    print(f"The location '{file_path}' exists.")

    # After the if statement we add the following nested if statements. This is to check that the path that has been entered is indeed a file or not like it might be a directory or folder.
    if os.path.isfile(file_path):
        print("That is indeed a file.")
    elif os.path.isdir(file_path):
        print("That is a directory.")
else:
    print("That location doesn't exists")