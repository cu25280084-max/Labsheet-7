# Q16_first_and_last_line
file = open("Q1.text", "r")
lines = file.readlines()
if len(lines) >= 1:
    print("First line:", lines[0].strip())
    print("Last line:", lines[-1].strip())
else:
    print("File is empty.")
file.close()
