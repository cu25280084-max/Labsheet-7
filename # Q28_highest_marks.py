# Q28_highest_marks
import csv

file = open("Q21_students.csv", "r")
var = csv.reader(file)
next(var)  # skip header
highest = 0
topper = ""
for row in var:
    marks = int(row[3])
    if marks > highest:
        highest = marks
        topper = row[0]
print("Topper:", topper)
print("Highest Marks:", highest)
file.close()
