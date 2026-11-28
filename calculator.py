print("===== STANDARD DIVISION (/) =====")
a = 38 / 2
b = 9 / 2
print("38 / 2 =", a)
print("Data type of 38 / 2:", type(a))
print("9 / 2 =", b)
print("Data type of 9 / 2:", type(b))
print("\n===== FLOOR DIVISION (//) =====")
c = 9 // 2
print("9 // 2 =", c)
print("Data type of 9 // 2:", type(c))
print("\n===== EXPONENTIATION (**) =====")
d = 10 ** 3
e = 2 ** 3
print("10 ** 3 =", d)
print("2 ** 3 =", e)

print("\n===== MODULUS (%) =====")

# Modulus returns the remainder of division
f = 7 % 5

print("7 % 5 =", f)

print("\n===== MIXED DATA TYPES =====")

# Adding an integer and a float produces a float
x = 10
y = 2.5

addition = x + y
multiplication = x * y

print("Integer + Float =", addition)
print("Data type of addition:", type(addition))

print("Integer * Float =", multiplication)
print("Data type of multiplication:", type(multiplication))





# Task 2: Operator Precedence & Interpreter Evaluation

# Construct the mathematical expression
result = (2 + 4) * 2 ** 3

# Display the result
print("Final Result:", result)
