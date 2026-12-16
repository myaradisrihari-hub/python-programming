
# ==========================================
# PYTHON REVISION MASTER
# VERSION 5: EXCEPTIONS, FILES & MODULES
# ==========================================


# ------------------------------------------
# 1. EXCEPTION HANDLING
# ------------------------------------------

# Basic try-except

try:
    a = 10
    b = 0
    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")


# Handling multiple exceptions

try:
    num = int(input("Enter a number: "))
    print(100 / num)

except ValueError:
    print("Please enter a valid number")

except ZeroDivisionError:
    print("Cannot divide by zero")


# Generic exception

try:
    x = 10 / 0

except Exception as e:
    print("Error:", e)


# ------------------------------------------
# 2. ELSE AND FINALLY
# ------------------------------------------

try:
    num = int(input("Enter number: "))
    result = 100 / num

except (ValueError, ZeroDivisionError):
    print("Invalid input")

else:
    print("Result:", result)
    # Executes only when no exception occurs

finally:
    print("Program completed")
    # Executes whether error occurs or not


# ------------------------------------------
# 3. RAISE EXCEPTION
# ------------------------------------------

# Manually generate an exception

age = 15

try:
    if age < 18:
        raise ValueError("Not eligible")

    print("Eligible")

except ValueError as e:
    print(e)


# ------------------------------------------
# 4. CUSTOM EXCEPTION
# ------------------------------------------

class InvalidAgeError(Exception):
    pass


try:
    age = 16

    if age < 18:
        raise InvalidAgeError("Age must be 18 or above")

except InvalidAgeError as e:
    print(e)


# ------------------------------------------
# 5. FILE HANDLING
# ------------------------------------------

# Creating and writing a file
# "w" creates a file or overwrites existing content

file = open("demo.txt", "w")
file.write("Hello Hari\n")
file.write("Learning Python")
file.close()


# Reading a file

file = open("demo.txt", "r")
content = file.read()
print(content)
file.close()


# Reading one line

file = open("demo.txt", "r")
print(file.readline())
file.close()


# Reading all lines into a list

file = open("demo.txt", "r")
print(file.readlines())
file.close()


# ------------------------------------------
# 6. FILE MODES
# ------------------------------------------

# "r" = Read
# "w" = Write (overwrites existing content)
# "a" = Append (adds content at the end)
# "x" = Create (error if file already exists)
# "r+" = Read and write
# "b" = Binary mode modifier, e.g. "rb", "wb"


# ------------------------------------------
# 7. APPENDING DATA
# ------------------------------------------

file = open("demo.txt", "a")
file.write("\nPython programming")
file.close()


# ------------------------------------------
# 8. USING WITH STATEMENT
# ------------------------------------------

# Automatically closes the file

with open("demo.txt", "r") as file:
    content = file.read()
    print(content)


# Writing using with

with open("student.txt", "w") as file:
    file.write("Name: Hari\n")
    file.write("Branch: CSE AIML")


# ------------------------------------------
# 9. FILE POINTER OPERATIONS
# ------------------------------------------

with open("demo.txt", "r") as file:

    print(file.tell())  # Current position

    print(file.read(5))

    print(file.tell())

    file.seek(0)        # Move to beginning

    print(file.read())


# ------------------------------------------
# 10. CHECK FILE EXISTENCE
# ------------------------------------------

import os

if os.path.exists("demo.txt"):
    print("File exists")
else:
    print("File does not exist")


# ------------------------------------------
# 11. DELETE A FILE
# ------------------------------------------

import os

if os.path.exists("student.txt"):
    os.remove("student.txt")
    print("File deleted")


# ------------------------------------------
# 12. MODULES
# ------------------------------------------

# A module is a Python file containing reusable code.

# Import complete module
import math

print(math.sqrt(25))
print(math.factorial(5))
print(math.pi)


# Import specific function
from math import sqrt

print(sqrt(36))


# Import with alias
import math as m

print(m.pow(2, 3))


# Import multiple functions
from math import sqrt, factorial

print(sqrt(49))
print(factorial(4))


# ------------------------------------------
# 13. BUILT-IN MODULES
# ------------------------------------------

import random
import datetime

# Random number
print(random.randint(1, 100))

# Random choice
fruits = ["Apple", "Mango", "Banana"]
print(random.choice(fruits))

# Current date and time
print(datetime.datetime.now())

# Current date
print(datetime.date.today())


# ------------------------------------------
# 14. USER-DEFINED MODULE
# ------------------------------------------

# Create another file named mymodule.py
#
# Inside mymodule.py write:
#
# def add(a, b):
#     return a + b
#
# def greet(name):
#     return "Hello " + name
#
# In this file, import the module:

import mymodule

print(mymodule.add(10, 20))
print(mymodule.greet("Hari"))


# ------------------------------------------
# 15. __NAME__ VARIABLE
# ------------------------------------------

# Code inside this block runs only when
# this file is executed directly.

def main():
    print("Main program running")

if __name__ == "__main__":
    main()


# ------------------------------------------
# 16. PACKAGES
# ------------------------------------------

# A package is a directory containing
# related Python modules.
#
# Example folder structure:
#
# mypackage/
#     __init__.py
#     calculator.py
#     greeting.py
#
# calculator.py:
# def add(a, b):
#     return a + b
#
# greeting.py:
# def greet():
#     print("Hello Hari")
#
# Import from package:

# from mypackage.calculator import add
# from mypackage.greeting import greet
#
# print(add(10, 20))
# greet()


# ------------------------------------------
# 17. PRACTICE MINI PROGRAMS
# ------------------------------------------

# Program 1: Safe division

def divide(a, b):
    try:
        return a / b

    except ZeroDivisionError:
        return "Cannot divide by zero"

print(divide(10, 2))
print(divide(10, 0))


# Program 2: Save student details

def save_student(name, marks):
    with open("students.txt", "a") as file:
        file.write(f"{name} - {marks}\n")

save_student("Hari", 90)
save_student("Ram", 85)


# Program 3: Read student details

with open("students.txt", "r") as file:
    print(file.read())


# Program 4: Count words in a file

with open("demo.txt", "r") as file:
    content = file.read()
    words = content.split()

    print("Total words:", len(words))


# ==========================================
# END OF VERSION 5
# EXCEPTIONS + FILES + MODULES
# ==========================================
