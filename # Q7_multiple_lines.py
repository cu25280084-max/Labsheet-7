# Q7_multiple_lines
file = open("Q7.text", "w")
print("Enter multiple lines (type 'end' to finish):")
while True:
    line = input()
    if line.lower() == "end":
        break
    file.write(line + "\n")

file.close()
print("Data written successfully.")
