# Q6_even_lines

file = open("Q1.text", "r")
for i, line in enumerate(file, start=1):
    if i % 2 == 0:
        print(line.strip())   # print even-numbered lines only
file.close()

