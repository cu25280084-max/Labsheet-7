# Q21_create_csv
import csv
file = open("Q21_students.csv", "w", newline="")
var = csv.writer(file)
var.writerow(["Name", "Course", "Semester", "Marks"])
var.writerow(["Devesh Chauhan", "MCA", "1st", 95])
var.writerow(["Ayush Chauhan", "MCA", "1st", 92])
var.writerow(["Jay", "MCA", "1st", 78])
var.writerow(["Ashutosh", "BCA", "1st", 88])
var.writerow(["Vivek Chauhan", "B.tech", "1st", 81])
file.close()

print("CSV file created successfully as Q21_students.csv")
