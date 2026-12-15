from os import listdir
from os.path import isfile, join

folder_directory = "delete duplicates"
lines = []
lines_after = []


def count_mails_in_text_file(current_file_directory, current_file_name):
    del lines[:]
    del lines_after[:]
    at_count = 0
    
    with open(current_file_directory, "r") as file:
        for line in file:
            lines.append(line)
    
    for line in range(0, len(lines) - 1):
        lines[line] = lines[line][:-1]
    
    line_count = len(lines)
    
    for current_line in range(0, line_count):
        if "@" in lines[current_line]:
            add = True
            for current in lines_after:
                if current != lines[current_line]:
                    pass
                elif current == lines[current_line]:
                    add = False
            
            if add == True:
                lines_after.append(lines[current_line])
            elif add == False:
                pass
        else:
            lines_after.append(lines[current_line])

    print(current_file_name)
    output_file = open(current_file_name, 'w')
    for item in lines_after:
        output_file.write(item + "\n")
    output_file.close()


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

            
