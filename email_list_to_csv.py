import os, csv

files = []
lines = []
emails = []



files = os.listdir("email list to csv/")

file_directory = ("email list to csv/" + files[0])
with open(file_directory) as file:
    lines = file.readlines()
    lines = [line.rstrip('\n') for line in open(file_directory)]

file_name = (os.path.splitext(file_directory)[0])
with open(file_name + ".csv", "w") as csv_file:
    writer = csv.writer(csv_file, delimiter = ",", quotechar = '"', quoting = csv.QUOTE_MINIMAL)
    writer.writerow(["E-mail:"])
    for line in lines:
        if "@" in line:
            writer.writerow([line])

# csv_file, delimiter = ",", quotechar = '"', quoting = csv.QUOTE_MINIMAL
# csv_file, dialect='excel', **fmtparams
# csv_file


