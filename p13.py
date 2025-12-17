size = 5
q = [0]*size
front = 0
rear = 0

# Enqueue
q[rear] = 10
rear = (rear + 1) % size

q[rear] = 20
rear = (rear + 1) % size

q[rear] = 30
rear = (rear + 1) % size

# Dequeue
print("Deleted:", q[front])
front = (front + 1) % size

# Display queue
print(q)
