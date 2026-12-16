
# ==========================================
# PYTHON REVISION MASTER
# VERSION 4: FUNCTIONS & RECURSION
# ==========================================


# ------------------------------------------
# 1. BASIC FUNCTION
# ------------------------------------------

# Syntax:
# def function_name():
#     statements

def greet():
    print("Hello Hari")

greet()   # Function call


# ------------------------------------------
# 2. FUNCTION WITH PARAMETERS
# ------------------------------------------

def greet_user(name):
    print("Hello", name)

greet_user("Hari")
greet_user("Ram")


# ------------------------------------------
# 3. MULTIPLE PARAMETERS
# ------------------------------------------

def add(a, b):
    print(a + b)

add(10, 20)


# ------------------------------------------
# 4. RETURN STATEMENT
# ------------------------------------------

def add(a, b):
    return a + b

result = add(10, 20)
print(result)

# Difference between print and return
def example1():
    print(100)

def example2():
    return 100

x = example1()  # Prints 100, returns None
y = example2()  # Returns 100

print(x)
print(y)


# ------------------------------------------
# 5. DEFAULT PARAMETERS
# ------------------------------------------

def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Hari")


# ------------------------------------------
# 6. KEYWORD ARGUMENTS
# ------------------------------------------

def student(name, age):
    print(name, age)

student(name="Hari", age=20)
student(age=20, name="Hari")


# ------------------------------------------
# 7. POSITIONAL ARGUMENTS
# ------------------------------------------

def subtract(a, b):
    return a - b

print(subtract(20, 10))
print(subtract(10, 20))


# ------------------------------------------
# 8. VARIABLE-LENGTH ARGUMENTS
# ------------------------------------------

# *args: Multiple positional arguments

def total(*args):
    print(args)
    print(sum(args))

total(10, 20, 30, 40)


# **kwargs: Multiple keyword arguments

def details(**krgs):
    print(krgs)

details(name="Hari", age=20, city="Hyderabad")


# ------------------------------------------
# 9. RETURN MULTIPLE VALUES
# ------------------------------------------

def calculate(a, b):
    return a+b, a-b, a*b

add, sub, mul = calculate(10, 5)

print(add)
print(sub)
print(mul)


# ------------------------------------------
# 10. VARIABLE SCOPE
# ------------------------------------------

# Local variable

def local_example():
    x = 10
    print(x)

local_example()

# Global variable

x = 100

def global_example():
    print(x)

global_example()

# Modifying global variable

count = 0

def update_count():
    global count
    count = count + 1

update_count()
print(count)


# ------------------------------------------
# 11. LAMBDA FUNCTION
# ------------------------------------------

# Syntax:
# lambda arguments: expression

square = lambda x: x*x
print(square(5))

add = lambda a, b: a+b
print(add(10, 20))

# Using lambda with sorted()
students = [("Hari", 90), ("Ram", 80), ("Raj", 95)]

students.sort(key=lambda student: student[1])
print(students)


# ------------------------------------------
# 12. MAP FUNCTION
# ------------------------------------------

numbers = [1, 2, 3, 4, 5]

# Apply function to every element
squares = list(map(lambda x: x*x, numbers))

print(squares)


# ------------------------------------------
# 13. FILTER FUNCTION
# ------------------------------------------

numbers = [1, 2, 3, 4, 5, 6]

# Select elements satisfying condition
even = list(filter(lambda x: x % 2 == 0, numbers))

print(even)


# ------------------------------------------
# 14. RECURSION
# ------------------------------------------

# A function calling itself

# Factorial using recursion

def factorial(n):

    # Base condition
    if n == 0 or n == 1:
        return 1

    # Recursive call
    return n * factorial(n-1)

print(factorial(5))


# ------------------------------------------
# 15. FIBONACCI USING RECURSION
# ------------------------------------------

def fibonacci(n):

    if n <= 1:
        return n

    return fibonacci(n-1) + fibonacci(n-2)

for i in range(7):
    print(fibonacci(i))


# ------------------------------------------
# 16. RECURSION VS LOOP
# ------------------------------------------

# Factorial using loop

def factorial_loop(n):
    result = 1

    for i in range(1, n+1):
        result *= i

    return result

print(factorial_loop(5))


# ------------------------------------------
# 17. PRACTICE MINI PROGRAMS
# ------------------------------------------

# Check even or odd

def check_even(num):
    return num % 2 == 0

print(check_even(10))


# Find largest of three numbers

def largest(a, b, c):
    return max(a, b, c)

print(largest(10, 50, 30))


# Check palindrome

def palindrome(word):
    return word == word[::-1]

print(palindrome("madam"))


# Count vowels

def count_vowels(text):
    count = 0

    for char in text.lower():
        if char in "aeiou":
            count += 1

    return count

print(count_vowels("programming"))


# Sum of list elements

def list_sum(numbers):
    total = 0

    for num in numbers:
        total += num

    return total

print(list_sum([10, 20, 30]))


# ==========================================
# END OF VERSION 4
# FUNCTIONS + RECURSION
# ==========================================
