
# ==========================================
# PYTHON REVISION MASTER FILE
# V7 - DSA PATTERNS
# ==========================================


# 1. TIME COMPLEXITY

# O(1) - Constant time
numbers = [10, 20, 30, 40]
print(numbers[0])

# O(n) - Linear time
for num in numbers:
    print(num)

# O(n²) - Quadratic time
for i in numbers:
    for j in numbers:
        print(i, j)


# 2. ARRAY / LIST TRAVERSAL

arr = [10, 20, 30, 40, 50]

for num in arr:
    print(num)


# 3. LINEAR SEARCH

arr = [10, 20, 30, 40, 50]
target = 30

for i in range(len(arr)):
    if arr[i] == target:
        print("Found at index:", i)
        break


# 4. TWO POINTERS

arr = [1, 2, 3, 4, 5, 6]

left = 0
right = len(arr) - 1

while left < right:
    print(arr[left], arr[right])
    left += 1
    right -= 1


# 5. SLIDING WINDOW (FIXED SIZE)

arr = [2, 1, 5, 1, 3, 2]
k = 3

window_sum = sum(arr[:k])
max_sum = window_sum

for i in range(k, len(arr)):
    window_sum += arr[i]
    window_sum -= arr[i-k]
    max_sum = max(max_sum, window_sum)

print("Maximum sum:", max_sum)


# 6. HASHING - DICTIONARY

arr = [1, 2, 2, 3, 3, 3]

frequency = {}

for num in arr:
    frequency[num] = frequency.get(num, 0) + 1

print(frequency)


# 7. HASHING - SET

arr = [1, 2, 2, 3, 4, 4]

unique = set(arr)

print(unique)


# 8. PREFIX SUM

arr = [1, 2, 3, 4, 5]

prefix = []
total = 0

for num in arr:
    total += num
    prefix.append(total)

print(prefix)


# 9. SORTING

arr = [5, 2, 8, 1, 3]

arr.sort()
print(arr)

arr.sort(reverse=True)
print(arr)


# 10. BINARY SEARCH

arr = [10, 20, 30, 40, 50]
target = 40

left = 0
right = len(arr) - 1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        print("Found at:", mid)
        break

    elif arr[mid] < target:
        left = mid + 1

    else:
        right = mid - 1


# 11. STACK - LIFO

stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print(stack.pop())
print(stack)


# 12. QUEUE - FIFO

from collections import deque

queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)

print(queue.popleft())
print(queue)


# 13. RECURSION

def factorial(n):

    if n == 0:
        return 1

    return n * factorial(n-1)


print(factorial(5))


# 14. LINKED LIST - BASIC

class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.next = third

current = first

while current:
    print(current.data)
    current = current.next


# ==========================================
# END OF V7
# ==========================================
