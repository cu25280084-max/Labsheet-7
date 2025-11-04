# Q23_average_csv
import csv
file = open("Q21_students.csv", "r")
var = csv.reader(file)
next(var)  # skip header
total = count = 0
for row in var:
    total += int(row[3])
    count += 1
print("Average Marks:", total / count)
file.close()
