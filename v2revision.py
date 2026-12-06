
# ==========================================
# PYTHON REVISION MASTER
# VERSION 2: STRINGS AND LISTS
# ==========================================


# ------------------------------------------
# 1. STRINGS
# ------------------------------------------

# Creating strings
name = "Hari"
message = 'Hello Python'

# Accessing characters (Indexing)
print(name[0])       # H
print(name[-1])      # i

# Slicing [start:stop:step]
word = "PYTHON"
print(word[0:3])     # PYT
print(word[2:])      # THON
print(word[:4])      # PYTH
print(word[::-1])    # NOHTYP (Reverse)

# String length
print(len(name))

# Changing case
print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title())

# Removing spaces
text = "  Hello  "
print(text.strip())
print(text.lstrip())
print(text.rstrip())

# Finding and replacing
text = "I love Java"
print(text.find("Java"))
print(text.replace("Java", "Python"))

# Checking string content
print(name.isalpha())       # Only alphabets?
print("123".isdigit())      # Only digits?
print("hello123".isalnum()) # Alphabets or digits?

# Checking beginning and ending
print(name.startswith("H"))
print(name.endswith("i"))

# Splitting and joining
sentence = "Python is easy"
words = sentence.split()
print(words)

result = "-".join(words)
print(result)

# String formatting
age = 20
print(f"My age is {age}")

# Strings are immutable
# name[0] = "h"  # Error


# ------------------------------------------
# 2. LISTS
# ------------------------------------------

# Creating lists
numbers = [10, 20, 30, 40]
fruits = ["Apple", "Mango", "Banana"]
mixed = [10, "Hari", 20.5, True]

# Accessing elements
print(numbers[0])
print(numbers[-1])

# Slicing
print(numbers[1:3])
print(numbers[:2])
print(numbers[::-1])

# Length
print(len(numbers))

# Adding elements
numbers.append(50)          # Add at end
numbers.insert(1, 15)       # Add at index
numbers.extend([60, 70])    # Add multiple

# Removing elements
numbers.remove(20)          # Remove value
numbers.pop()               # Remove last element
numbers.pop(0)              # Remove by index
# del numbers[0]             # Delete by index
# numbers.clear()            # Remove everything

# Updating elements
fruits[0] = "Orange"
print(fruits)

# Searching
print(30 in numbers)
print(numbers.index(30))
print(numbers.count(30))

# Sorting
marks = [50, 20, 90, 40]
marks.sort()                 # Ascending
print(marks)

marks.sort(reverse=True)     # Descending
print(marks)

# Reverse
marks.reverse()
print(marks)

# Minimum, maximum and sum
print(min(marks))
print(max(marks))
print(sum(marks))


# ------------------------------------------
# 3. LOOPING THROUGH LISTS
# ------------------------------------------

fruits = ["Apple", "Mango", "Banana"]

# Direct iteration
for fruit in fruits:
    print(fruit)

# Using index
for i in range(len(fruits)):
    print(i, fruits[i])

# Using enumerate
for index, fruit in enumerate(fruits):
    print(index, fruit)


# ------------------------------------------
# 4. LIST COMPREHENSION (INTRODUCTION)
# ------------------------------------------

# Basic syntax:
# [expression for item in iterable]

squares = [x*x for x in range(1, 6)]
print(squares)

# With condition
even = [x for x in range(1, 11) if x % 2 == 0]
print(even)


# ------------------------------------------
# 5. COPYING LISTS
# ------------------------------------------

a = [10, 20, 30]

b = a.copy()       # Independent shallow copy
c = a[:]           # Another shallow copy

print(a)
print(b)
print(c)


# ------------------------------------------
# 6. NESTED LISTS
# ------------------------------------------

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])       # First row
print(matrix[1][2])    # 6

for row in matrix:
    for value in row:
        print(value)


# ------------------------------------------
# 7. PRACTICE MINI PROGRAMS
# ------------------------------------------

# Reverse a string
text = "Python"
print(text[::-1])

# Count vowels
text = "programming"
count = 0

for char in text:
    if char.lower() in "aeiou":
        count += 1

print("Vowels:", count)

# Find largest number
nums = [10, 50, 20, 90, 30]
print("Largest:", max(nums))

# Find even numbers
nums = [1, 2, 3, 4, 5, 6]
for num in nums:
    if num % 2 == 0:
        print(num)


# ==========================================
# END OF VERSION 2
# STRINGS + LISTS
# ==========================================
