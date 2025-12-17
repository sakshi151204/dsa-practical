# Priority Queue using Array
pq = []

# Insert elements (priority, value)
pq.append((2, "Low"))
pq.append((1, "High"))
pq.append((3, "Very Low"))

# Sort according to priority
pq.sort()

# Delete element with highest priority
print("Deleted:", pq.pop(0))

# Display queue
print("Priority Queue:", pq)
