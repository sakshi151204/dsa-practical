class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

top = None

# Push
for x in [10, 20, 30]:
    n = Node(x)
    n.next = top
    top = n

# Pop 2 elements
for _ in range(2):
    if top:
        print("Popped:", top.data)
        top = top.next

# Display stack
temp = top
while temp:
    print(temp.data)
    temp = temp.next
 