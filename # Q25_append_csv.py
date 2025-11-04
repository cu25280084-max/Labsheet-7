# Q25_append_csv
import csv
file = open("Q21_students.csv", "a", newline="")
var = csv.writer(file)
var.writerow(["Ritik", "MCA", "1st", 89])
file.close()
print("New record added successfully.")
