# Q17_remove_blank_lines
file = open("Q1.text", "r")
lines = file.readlines()
file.close()
file = open("Q1.text", "w")
for line in lines:
    if line.strip() != "":   # write only non-empty lines
        file.write(line)
file.close()
print("Blank lines removed successfully.")
