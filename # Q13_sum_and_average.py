# Q13_sum_and_average
file = open("Q13_numbers.text", "w")
file.write("10 20 30 40 50")
file.close()
print("File created successfully with numbers.")
#file Created

file = open("Q13_numbers.text", "r")
numbers = file.read().split()
numbers = [int(n) for n in numbers]
total = sum(numbers)
avg = total / len(numbers)
print("Sum:", total)
print("Average:", avg)
file.close()
