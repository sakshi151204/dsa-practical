class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Create circular linked list
head = Node(10)
second = Node(20)
third = Node(30)

head.next = second
second.next = third
third.next = head   # circular link

# Traversal
temp = head
while True:
    print(temp.data, end=" -> ")
    temp = temp.next
    if temp == head:
        break
