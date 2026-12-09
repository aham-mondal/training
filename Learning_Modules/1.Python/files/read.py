# Python reading files (.txt, .json, .csv)

import json
import csv

file_path_txt = "files/output.txt"
try:
    with open(file_path_txt, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("The file was not found.")

print()

file_path_json = "files/output.json"
try:
    with open(file_path_json, "r") as file:
        content = json.load(file)
        print(content)
        print(content["name"])
except FileNotFoundError:
    print("The file was not found.")

print()

file_path_csv = "files/output.csv"
try:
    with open(file_path_csv, "r") as file:
        content = csv.reader(file)
        print(content) # Gives the memory address
        # print(content["name"])
        for line in content:
            print(line[0])
        # We can access line by line using print(line[0]) inside the for loop to access each element in the form of a 2D list.
except FileNotFoundError:
    print("The file was not found.")

# These are the few ways we access and read a file using python (.txt, .json and .csv)