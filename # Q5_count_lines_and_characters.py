# Q5_count_lines_and_characters

file = open("Q1.text", "r")
data = file.read()
lines = data.splitlines()      # splits text into separate lines
characters = len(data)         # counts all characters
print("Total lines:", len(lines))
print("Total characters:", characters)
file.close()
