# Q19_sort_words
file = open("Q1.text", "r")
words = file.read().split()
file.close()
words.sort()
file2 = open("Q19_sorted.text", "w")
for word in words:
    file2.write(word + "\n")
file2.close()
print("Words sorted alphabetically and saved in Q19_sorted.text")
