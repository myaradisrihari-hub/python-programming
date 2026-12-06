
# ==========================================
# PYTHON REVISION MASTER
# VERSION 3: TUPLES, SETS & DICTIONARIES
# ==========================================


# ------------------------------------------
# 1. TUPLES
# ------------------------------------------

# Creating tuples
numbers = (10, 20, 30, 40)
names = ("Hari", "Ram", "Raj")

# Single element tuple (comma is compulsory)
single = (10,)

# Accessing elements
print(numbers[0])
print(numbers[-1])

# Slicing
print(numbers[1:3])
print(numbers[::-1])

# Length
print(len(numbers))

# Counting and searching
print(numbers.count(20))
print(numbers.index(30))

# Looping
for num in numbers:
    print(num)

# Tuple unpacking
person = ("Hari", 20, "Python")
name, age, skill = person

print(name)
print(age)
print(skill)

# Tuple is immutable
# numbers[0] = 100  # Error

# Convert tuple to list and back
temp = list(numbers)
temp[0] = 100

numbers = tuple(temp)
print(numbers)

# Tuple concatenation
a = (1, 2)
b = (3, 4)
print(a + b)

# Tuple repetition
print(a * 2)


# ------------------------------------------
# 2. SETS
# ------------------------------------------

# Creating sets
numbers = {10, 20, 30, 40}
unique = {1, 2, 2, 3, 3, 4}

print(unique)  # Duplicates removed

# Empty set
empty_set = set()   # Not {}

# Adding elements
numbers.add(50)
numbers.update([60, 70])

# Removing elements
numbers.remove(20)    # Error if absent
numbers.discard(100)  # No error if absent
numbers.pop()         # Removes an arbitrary element
# numbers.clear()     # Removes all elements

# Membership checking
print(30 in numbers)

# Looping
for num in numbers:
    print(num)

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Union: All unique elements
print(a | b)
print(a.union(b))

# Intersection: Common elements
print(a & b)
print(a.intersection(b))

# Difference: Elements in a but not b
print(a - b)
print(a.difference(b))

# Symmetric difference: Elements in either set, not both
print(a ^ b)

# Subset and superset
x = {1, 2}
y = {1, 2, 3, 4}

print(x.issubset(y))
print(y.issuperset(x))


# ------------------------------------------
# 3. DICTIONARIES
# ------------------------------------------

# Creating dictionary
student = {
    "name": "Hari",
    "age": 20,
    "branch": "CSE AIML"
}

# Accessing values
print(student["name"])
print(student.get("age"))

# Adding new key-value pair
student["college"] = "IARE"

# Updating values
student["age"] = 21

# Removing elements
student.pop("age")
# del student["branch"]
# student.clear()

# Get all keys
print(student.keys())

# Get all values
print(student.values())

# Get key-value pairs
print(student.items())

# Checking keys
print("name" in student)

# Loop through dictionary
for key in student:
    print(key, student[key])

# Loop through key-value pairs
for key, value in student.items():
    print(key, value)

# Update multiple values
student.update({
    "age": 20,
    "city": "Hyderabad"
})

# Set default
student.setdefault("country", "India")

# Dictionary length
print(len(student))


# ------------------------------------------
# 4. NESTED DICTIONARY
# ------------------------------------------

students = {
    "student1": {
        "name": "Hari",
        "marks": 90
    },
    "student2": {
        "name": "Ram",
        "marks": 85
    }
}

print(students["student1"]["name"])
print(students["student2"]["marks"])


# ------------------------------------------
# 5. DICTIONARY COMPREHENSION
# ------------------------------------------

# Basic syntax:
# {key: value for item in iterable}

squares = {x: x*x for x in range(1, 6)}
print(squares)

# With condition
even_squares = {
    x: x*x for x in range(1, 11) if x % 2 == 0
}
print(even_squares)


# ------------------------------------------
# 6. TYPE CONVERSION
# ------------------------------------------

numbers = [1, 2, 2, 3, 3, 4]

# List to set (remove duplicates)
unique_numbers = set(numbers)
print(unique_numbers)

# Set to list
new_list = list(unique_numbers)

# List to tuple
new_tuple = tuple(numbers)

# Tuple to set
new_set = set(new_tuple)

print(new_list)
print(new_tuple)
print(new_set)


# ------------------------------------------
# 7. PRACTICE MINI PROGRAMS
# ------------------------------------------

# Remove duplicates from list
nums = [1, 2, 2, 3, 3, 4]
print(list(set(nums)))

# Find common elements
a = {10, 20, 30}
b = {20, 30, 40}
print(a & b)

# Count frequency using dictionary
items = ["apple", "banana", "apple", "mango", "banana", "apple"]

frequency = {}

for item in items:
    frequency[item] = frequency.get(item, 0) + 1

print(frequency)

# Find student marks
marks = {
    "Hari": 90,
    "Ram": 80,
    "Raj": 75
}

print("Highest marks:", max(marks.values()))


# ==========================================
# END OF VERSION 3
# TUPLES + SETS + DICTIONARIES
# ==========================================
