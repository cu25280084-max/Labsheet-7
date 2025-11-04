# Q22_read_csv
import csv
file = open("Q21_students.csv", "r")
var = csv.reader(file)
for row in var:
    print(row)
file.close()
