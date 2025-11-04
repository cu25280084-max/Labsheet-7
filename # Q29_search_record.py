# Q29_search_record
import csv

name = input("Enter student name to search: ")
file = open("Q21_students.csv", "r")
var = csv.reader(file)
found = False
for row in var:
    if row[0].lower() == name.lower():
        print("Record found:", row)
        found = True
        break
if not found:
    print("Record not found.")
file.close()
