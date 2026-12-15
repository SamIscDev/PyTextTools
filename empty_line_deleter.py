import os

files = os.listdir("delete empty lines/")
encoding_type = "ANSI" # utf-8 / ANSI / Unicode
lines = []
new_lines = []

for num in range(len(files)):
    current_file_directory = ("delete empty lines/" + files[num])
    # data = open(file, encoding=encoding_type)
    with open(current_file_directory, "r") as file:
        for line in file:
            lines.append(line)       
    #lines = file.readlines()
    #lines = [line.rstrip() for line in lines]
    #data.close()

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
    
    """
    # file_name = "" #(os.path.splitext(file)[0])
    with open("delete empty lines/result.txt", "w", encoding=encoding_type) as output:
        for line in new_lines:
            output.write("%s" % line)
            #output.write(line)
            """
        
    #print(text, file=output)
    #output.close()
    


