# Task 1: Case Conversions

model_output = "aI is the Future of Everything"
print("Original:", model_output)
print("Uppercase:", model_output.upper())
print("Lowercase:", model_output.lower())
print("Capitalize:", model_output.capitalize())
print("Title Case:", model_output.title())


# Task 2: String Stripping
response = "   ???Hello Human???   "

# Remove leading and trailing spaces
print(repr(response.strip()))


# Task 3: String Replacement and Counting

text = "ML is a critical component of the modern AI. ML techniques are advancing rapidly."

# Replace ML with Machine Learning
new_text = text.replace("ML", "Machine Learning")
print("Replaced Text:", new_text)

# Count case-sensitive occurrences
count_text = "AI is the Future. Embrace the future of AI."

print("Original Count:", count_text.count("future"))

# Count without case sensitivity
print("Case-Insensitive Count:", count_text.lower().count("future"))

# Remove spaces and question marks
print(repr(response.strip(" ?")))


# Task 4: String Operations

# 1. Splitting
sentence = "a breakthrough at every step"
words = sentence.split()

print("Split Words:", words)
print("Data Type:", type(words))

# 2. Joining
terms = ['AI', 'ML', 'genai', 'LLM', 'NLP']

print("Comma Join:", ", ".join(terms))
print("Pipeline Join:", " | ".join(terms))

# 3. Removing URL Prefix
url = "https://example.com"
print("URL:", url.removeprefix("https://"))

# 4. Removing File Suffix
file_name = "state_of_AI_2025.pdf"

print("Without Extension:", file_name.removesuffix(".pdf"))

# Proving immutability
file_name.removesuffix(".pdf")
print("Original File Name:", file_name)

clean_file = file_name.removesuffix(".pdf")
print("New File Name:", clean_file)

# 5. String item assignment error
message = "Hello"

try:
    message[0] = 'X'
except TypeError as e:
    print("Error:", e)


# Task 5: String Indexing and Slicing

# 1. Indexing
message = "GenAI is amazing"

print("Original:", message)

# Positive indexing
print("First Character:", message[0])
print("Second Character:", message[1])
print("Last Position:", message[15])

# Negative indexing
print("Last Character:", message[-1])
print("Character at -8:", repr(message[-8]))

# 2. Concatenation
first = "Hello"
second = "Python"
age = 20

combined = first + " " + second
print("Concatenation:", combined)

# Convert integer into string
result = "Age: " + str(age)
print(result)

# 3. Repetition
print("Repetition:", "=" * 30)

# 4. Slicing
text = "machine learning"

print("Machine:", text[0:7])
print("Machine:", text[:7])
print("From Index 13:", text[13:])
print("Alternative Characters:", text[::2])
print("Reversed String:", text[::-1])
