# 1. Double quotes
message = "AI is here to assist you."
print(message)

# 2. Single quotes with apostrophe using backslash
message2 = 'AI says I\'m here to assist you'
print(message2)
# 3. Multi-line string using triple quotes
message3 = """Welcome to Python.
Learning string formatting.
Python is easy to learn."""
print(message3)
# 4. Newline (\n) and tab (\t)
message4 = "Name:\tAI Assistant\nSubject:\tPython Programming\nStatus:\tLearning"
print(message4)




# 1. Default input() behavior
age = input("Enter your age: ")

# Check data type
print("Data type:", type(age))

# 2. String concatenation
print("User is " + age + " years old")

# 3. Demonstrate string multiplication
iterations = input("Enter iterations: ")
datasets = input("Enter datasets: ")

print("String multiplication:", iterations * int(datasets))

# 4. Convert inputs into integers
iterations = int(iterations)
datasets = int(datasets)

# Perform arithmetic multiplication
result = iterations * datasets
print("Multiplication result:", result)

