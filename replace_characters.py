import os

files = os.listdir("replace characters/")
encoding_type = "utf-8" # utf-8 / ANSI / Unicode
to_replace = ","
replace_with = " "

for num in range(len(files)):
    file = ("replace characters/" + files[num])
    data = open(file, encoding=encoding_type)
    text = data.read().replace(to_replace, replace_with)
    data.close()
    
    file_name = (os.path.splitext(file)[0])
    output = open("replaced/" + file_name + " replaced.txt", "w", encoding=encoding_type)
    print(text, file=output)
    output.close()
    


