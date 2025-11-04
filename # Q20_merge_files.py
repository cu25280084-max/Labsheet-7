# Q20_merge_files
file1 = open("Q1.text", "r")
file2 = open("Q7.text", "r")
merged = open("Q20_merged.text", "w")
merged.write(file1.read())
merged.write("\n")              # add a line break between files
merged.write(file2.read())
file1.close()
file2.close()
merged.close()

print("Files merged successfully into Q20_merged.text")
