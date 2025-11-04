# Q27_display_columns
import csv

file = open("Q21_students.csv", "r")
var = csv.reader(file)
next(var)  # skip header
print("Name\t\tMarks")
for row in var:
    print(row[0], "\t", row[3])
file.close()
