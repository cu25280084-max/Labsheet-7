# Q26_copy_csv
import csv

file1 = open("Q21_students.csv", "r")
file2 = open("Q26_students_copy.csv", "w", newline="")
var1 = csv.reader(file1)
var2 = csv.writer(file2)
for row in var1:
    var2.writerow(row)
file1.close()
file2.close()
print("Data copied successfully to Q26_students_copy.csv")
