import os

files = os.listdir("text to email list/")
encoding_type = "utf-8" # utf-8 / ANSI / Unicode

for num in range(len(files)):
    file = ("text to email list/" + files[num])
    print("text to email list/" + files[num])
    data = open(file, encoding=encoding_type)
    word_list = data.read().split()
    emails = []
    for word in word_list:
        if "@" in word:
            emails.append(word)
    data.close()

    file_name = (os.path.splitext(file)[0])

    output = open("emails/" + file_name + " email list.txt", "a", encoding=encoding_type)
    for email in emails:
        print(email, file=output)
    output.close()
