class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

# Create first node
head = Node(10)
tail = head

# -------- Insert at Beginning --------
new = Node(5)
new.next = head
head.prev = new
head = new

# -------- Insert at End --------
new = Node(20)
tail.next = new
new.prev = tail
tail = new

# -------- Delete from Beginning --------
head = head.next
head.prev = None

# -------- Delete from End --------
tail = tail.prev
tail.next = None

# -------- Display List --------
temp = head
while temp != None:
    print(temp.data, end=" <-> ")
    temp = temp.next
