# Python writing files (.txt, .json, .csv)
import json
import csv

txt_data = "I Like Pizza"

file_path = "files/output.txt"

# with is statement using which we open an file and after the with block is done it automatically closes the file and we do not have to manually close the files.
# NOTE: But it is a good practice to always close a file when we tend to open it.

# w = open a file object of already created file.
# x = open a file object if the file is not created it creates one and if it is created it gives an error
# a = appends the content to the already existing file.
with open (file_path, "w") as file: # file is the name of the File object.
    file.write(txt_data)
    print(f"txt file '{file_path}' was created.")

employees = ["Eugene", "Spongebob", "Squarepants", "Patrick"]

with open (file_path, "a") as file: # file is the name of the File object.
    # file.write(employees)  # TypeError.
    for employee in employees:
        file.write("\n" + employee)
    print(f"txt file '{file_path}' was created.")


# JSON OUTPUT

json_employees = {
    "name": "spongebob",
    "age": 30,
    "job": "cook"
}
file_path_json = "files/output.json"

try:
    with open(file_path_json, "w") as file:
        json.dump(json_employees, file, indent=4)
        print(f"json file '{file_path}' was created.")
except:
    print("That file already exists.")


# CSV OUTPUT

csv_employees = [["Name", "Age", "Job"],
                 ["Spongebob", 30, "cook"],
                 ["Patrick", 50, "manager"],
                 ["Sandy", 27, "scientist"]]

file_path_csv = "files/output.csv"

try:
    with open(file_path_csv, "w", newline="") as file:
        writer = csv.writer(file)
        for i in csv_employees:
            writer.writerow(i)
        print(f"csv file '{file_path_csv}' was created.")
except:
    print("That file already exists.")