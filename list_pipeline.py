
# Task 1: String Reversal and Formatting

# 1. String reversal using slicing
text = "Hello Python"
print("Original String:", text)
print("Reversed String:", text[::-1])

# 2. Traditional concatenation
msg = "hello"
model_name = "GPT"
version = 4

print(msg + " from " + model_name + "-version " + str(version) + "!")

# 3. F-string formatting
print(f"{msg} from {model_name}-version {version}!")


# Task 2: Floating-Point Formatting

total_cost = 0.12345678

# Display four decimal places
print(f"Cost (4 decimals): {total_cost:.4f}")

# Display six decimal places
print(f"Cost (6 decimals): {total_cost:.6f}")















# Task 3: List Initialization

# Create a list with different data types
sample_list = ["GPT4", True, 10, 10.20, "Gemini"]

# Create empty lists
empty_list1 = []
empty_list2 = list()
# Display list information
print(sample_list)
print(type(sample_list))
print(len(sample_list))
print(id(sample_list))
print(empty_list1)
print(empty_list2)

# Task 4: List Indexing
sample_list = ["GPT4", True, 10, 10.20, "Gemini"]
# 1. Forward indexing
print(sample_list[0])
print(sample_list[1])
print( sample_list[2])
# 2. Negative indexing
print(sample_list[-1])
print(sample_list[-2])
# 3. Handling IndexError
try:
    print(sample_list[5])
except IndexError as e:
    print("Error:", e)





# Task 5: List Mutability

sample_list = ["GPT4", True, 10, 10.20, "Gemini"]
print(sample_list)
initial_id = id(sample_list)
print(initial_id)
sample_list[1] = False
# Display updated list
print(sample_list)
updated_id = id(sample_list)
print(updated_id)

# Verify memory identity
print(initial_id == updated_id)

# 1. append()
list1 = [1, 2, 3]
list1.append([4, 5])
print("After append:", list1)

# 2. extend()
list2 = [1, 2, 3]
list2.extend(["X", "Y", "Z"])
print("After extend:", list2)
print("Length after extend:", len(list2))

# 3. insert()
list3 = [1, 2, 3, 4, 5]
list3.insert(3, False)
print("After insert:", list3)




# Create a nested list
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, [9, 10]]
]
# Count top-level elements
print("Matrix:", matrix)
print("Matrix Length:", len(matrix))
# Retrieve 6 using two-level indexing
print("Value 6:", matrix[1][2])
# Retrieve 10 using three-level indexing
print("Value 10:", matrix[2][2][1])

# Task 8: List Deletion Methods

# 1. pop() - removes the last element
numbers = [10, 20, 30, 40, 50]

removed = numbers.pop()
print("Removed Last Element:", removed)
print("Updated List:", numbers)

# 2. pop(1) - removes element at index 1
removed = numbers.pop(1)
print("Removed Index 1:", removed)
print("Updated List:", numbers)

# 3. pop(-2) - removes second-last element
removed = numbers.pop(-2)
print("Removed Negative Index -2:", removed)
print("Updated List:", numbers)

# 4. clear() - removes all elements
numbers.clear()
print("After Clear:", numbers)
print("Final Length:", len(numbers))


