# Q11_search_word
word = input("Enter word to search from Q1.text: ")
file = open("Q1.text", "r")
text = file.read()
if word in text:
    print("Word found!")
else:
    print("Word not found.")
file.close()
