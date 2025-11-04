# Q24_count_rows_cols
import csv
file = open("Q21_students.csv", "r")
var = csv.reader(file)
rows = list(var)
print("Number of rows:", len(rows) - 1)  # excluding header
print("Number of columns:", len(rows[0]))  # based on header
file.close()
