# Q14_longest_line
file = open("Q1.text", "r")
lines = file.readlines()
longest = max(lines, key=len)
print("Longest line:")
print(longest.strip())
file.close()
