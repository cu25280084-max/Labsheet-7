# Q12_count_word
word = input("Enter word: ")
file = open("Q1.text", "r")
text = file.read().lower().split()
count = text.count(word.lower())
print("Occurrences:", count)
file.close()
