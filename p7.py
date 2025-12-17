class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Create Linked List
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

# Insert at end
new = Node(40)
temp = head
while temp.next != None:
    temp = temp.next
temp.next = new

# Delete element 20
temp = head
while temp.next != None:
    if temp.next.data == 20:
        temp.next = temp.next.next
        break
    temp = temp.next

# Display Linked List
temp = head
while temp != None:
    print(temp.data, end=" -> ")
    temp = temp.next
 