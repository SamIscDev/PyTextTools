import os

files = os.listdir("splitter/")
encoding_type = "utf-8" # ANSI utf-8

global lines
lines = []
line_count = 0
group = 0
    
def split(lines_sub, split_amount, group):
    line_count = 0
    list_to_print = []
    for line in lines_sub:
        line_count += 1
        if line_count <= split_amount:
            list_to_print.append(line)
        else:
            pass
    print("List to print:")
    print(list_to_print)
        
    """ print list_to_print to text with the name and group name """
    if filename.endswith(".txt"):
        filename2 = filename[:-4]
    with open(filename2 + " " + str(group) + "x" + str(split_amount) + ".txt", "w") as f:
        for item in list_to_print:
            f.write(item)
            
    """ remove printed lines """
    print("Rest:")
    # global lines
    lines = lines_sub[split_amount:]
    print(lines)
    return lines

for num in range(len(files)):

    filename = ("splitter/" + files[num])

    with open(filename) as file:
        lines = file.readlines()

    group = 0
    while lines != []:
        group += 1
        lines = split(lines, 50, group)
    #input()
    
"""

"""
