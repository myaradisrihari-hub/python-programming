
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
print(type(Node))
while current:
    print(current.data)
    current = current.next
