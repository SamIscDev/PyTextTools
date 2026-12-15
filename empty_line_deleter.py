import os

files = os.listdir("delete empty lines/")
encoding_type = "ANSI" # utf-8 / ANSI / Unicode
lines = []
new_lines = []

for num in range(len(files)):
    current_file_directory = ("delete empty lines/" + files[num])

    with open(current_file_directory, "r") as file:
        for line in file:
            lines.append(line)       

    for line in lines:
        if line == "":
            pass
        elif line ==  "\n":
            pass
        else:
            print(line)
            new_lines.append(line)

    output = open("delete empty lines/result.txt", "a")
    for line in new_lines:
        output.write(line)
    output.close()
