# Python writing files (.txt, .json, .csv)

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
