# Q9_copy_file
file1 = open("Q1.text", "r")
file2 = open("Q9_copy.text", "w")
for line in file1:
    file2.write(line)
file1.close()
file2.close()
print("File copied successfully.")
