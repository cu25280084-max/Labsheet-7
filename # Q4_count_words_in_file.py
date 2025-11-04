# Q4_count_words_in_file

file = open("Q1.text", "r")
data = file.read()
words = data.split()        # splits text into words
print("Total words in file:", len(words))
file.close()
