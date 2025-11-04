# Q10_convert_to_uppercase
file1 = open("Q1.text", "r")
file2 = open("Q10_copy.text", "w")
for line in file1:
    file2.write(line.upper())   # directly write uppercase content
file1.close()
file2.close()
print("File converted to uppercase and saved as Q10_copy.text")
