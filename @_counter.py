from os import listdir
from os.path import isfile, join

folder_directory = "@ counter"
lines = []


def count_mails_in_text_file(current_file_directory, current_file_name):
    del lines[:]
    at_count = 0
    
    with open(current_file_directory, "r") as file:
        for line in file:
            lines.append(line)
    
    for line in range(0, len(lines) - 1):
        lines[line] = lines[line][:-1]
    
    line_count = len(lines)
    
    for current_line in range(0, line_count):
        if "@" in lines[current_line]:
            at_count += 1
            global total_count
            total_count += 1

    print(current_file_name + ": " + str(at_count))

def main():
    file_names = [f for f in listdir(folder_directory)
                  if isfile(join(folder_directory, f))]
    
    global total_count
    total_count = 0

    for current_file_name in file_names:
        current_file_directory = folder_directory + "\\" + current_file_name
        count_mails_in_text_file(current_file_directory, current_file_name)

    print("TOTAL: " + str(total_count))

main()

            
