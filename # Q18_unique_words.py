# Q18_unique_words
file = open("Q1.text", "r")
text = file.read().split()
file.close()

unique_words = set(text)

file2 = open("Q18_unique.text", "w")
for word in unique_words:
    file2.write(word + "\n")
file2.close()

print("Unique words stored in Q18_unique.text")
