# 1. Declare numeric variables
age = 25              # Integer
temperature = 12.3    # Float

print("Initial age:", age)
print("Initial temperature:", temperature)

# 2. Demonstrate assignment (=) and comparison (==)
result = (age == 40)
print("Is age equal to 40?", result)  # False

# 3. Augmented assignment operators

age += 5
print("After += 5, age:", age)

age -= 3
print("After -= 3, age:", age)

age *= 2
print("After *= 2, age:", age)

# Apply augmented assignment to temperature
temperature += 2.5
print("Updated temperature:", temperature)



# Task 2: Strings & Utility Functions (len() and type())

# 1. Declare a string variable
model_name = "OpenAI GPT"

# 2. Calculate and display the total character count
print("Model Name:", model_name)
print("Total Characters:", len(model_name))

# 3. Check and display the data types
print("Type of model_name:", type(model_name))

# Declare a float variable
temperature = 12.3

print("Temperature:", temperature)
print("Type of temperature:", type(temperature))

# 1. LIST - Ordered and Mutable
print("----- LIST -----")
my_list = [10, "Python", 12.5, True]
print("Original List:", my_list)
print("Element at index 0:", my_list[0])
print("Element at index 1:", my_list[1])
print("Element at index 2:", my_list[2])
# Modifying a list
my_list[0] = 20
print("Updated List:", my_list)
# 2. TUPLE - Ordered and Immutable
print("\n----- TUPLE -----")
location = (17.3850, 78.4867)
print("Location Coordinates:", location)
print("Latitude:", location[0])
print("Longitude:", location[1])
# 3. SET - Unordered and Unique Elements
print("\n----- SET -----")
my_set = {10, 20, 30, 20, 10, 40}
print("Original Set with duplicates:", my_set)
print("Number of unique elements:", len(my_set))
# Adding a new element
my_set.add(50)
print("Updated Set:", my_set)
# 4. DICTIONARY - Key-Value Pairs
print("\n----- DICTIONARY -----")
student = {
    "name": "Rahul",
    "age": 21,
    "course": "Python"
}

print("Original Dictionary:", student)

# Accessing values using keys
print("Student Name:", student["name"])
print("Student Age:", student["age"])

# Reassigning an existing key
student["age"] = 22

print("Updated Dictionary:", student)







# 1. Immutable Integer Test
print("----- IMMUTABLE INTEGER TEST -----")
x = 10
print("Initial value of x:", x)
print("Initial memory address of x:", id(x))
# Reassign integer variable
x = 20
print("Updated value of x:", x)
print("New memory address of x:", id(x))
# 2. Mutable List Test
print("\n----- MUTABLE LIST TEST -----")
numbers = [1, 2, 3]
print("Initial list:", numbers)
print("Initial memory address of list:", id(numbers))
# Append a new element to the existing list
numbers.append(4)
print("Updated list:", numbers)
print("New memory address of list:", id(numbers))
# 3. Compare memory identities
print("\n----- MEMORY ADDRESS COMPARISON -----")
print("Integer identity changed:", id(x) != id(10))
print("List identity remains the same:",
      id(numbers) == id(numbers))

