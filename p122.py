class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

front = rear = None

# Enqueue
for x in [10, 20, 30]:
    n = Node(x)
    if rear == None:
        front = rear = n
    else:
        rear.next = n
        rear = n

# Dequeue
print("Deleted:", front.data)
front = front.next

# Display Queue
temp = front
while temp:
    print(temp.data)
    temp = temp.next
