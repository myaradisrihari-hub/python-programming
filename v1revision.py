
# ==========================================
# PYTHON REVISION MASTER
# Level 1: Python Fundamentals
# ==========================================


# 1. PRINT & VARIABLES
name = "Hari"
age = 20
percentage = 85.5

print(name)
print(age)
print("My name is", name)


# 2. INPUT & TYPE CONVERSION
user_name = input("Enter your name: ")
number = int(input("Enter a number: "))
price = float(input("Enter price: "))

print(user_name, number, price)

# Type conversion
x = int("10")
y = float("20.5")
z = str(100)


# 3. OPERATORS
a = 10
b = 3

print(a + b)    # Addition
print(a - b)    # Subtraction
print(a * b)    # Multiplication
print(a / b)    # Division
print(a // b)   # Floor division
print(a % b)    # Remainder
print(a ** b)   # Power

# Comparison: ==, !=, >, <, >=, <=
print(a > b)

# Logical: and, or, not
print(a > 5 and b < 5)


# 4. IF, ELIF, ELSE
marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")


# 5. NESTED IF
age = 20

if age >= 18:
    if age >= 21:
        print("Eligible for both")
    else:
        print("Adult")
else:
    print("Minor")


# 6. FOR LOOP
for i in range(5):
    print(i)

# range(start, stop, step)
for i in range(1, 10, 2):
    print(i)


# 7. WHILE LOOP
i = 1

while i <= 5:
    print(i)
    i += 1


# 8. BREAK
for i in range(10):
    if i == 5:
        break
    print(i)


# 9. CONTINUE
for i in range(5):
    if i == 2:
        continue
    print(i)


# 10. NESTED LOOPS
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
# ==========================================
# END OF LEVEL 1 REVISION
# ==========================================
