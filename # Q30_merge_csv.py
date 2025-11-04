# Q30_merge_csv
import csv

files = ["Q21_students.csv", "Q26_students_copy.csv"]
output = open("Q30_merged.csv", "w", newline="")
writer = csv.writer(output)
header_written = False
for f in files:
    with open(f, "r") as file:
        var = csv.reader(file)
        header = next(var)
        if not header_written:
            writer.writerow(header)
            header_written = True
        for row in var:
            writer.writerow(row)
output.close()
print("Q21_students.csv and Q26_students_copy.csv merged successfully into Q30_merged.csv")
