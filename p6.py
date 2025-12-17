arr = [10, 20, 30, 40]
print(arr)

# Insertion
arr.append(50)
print("After insertion:", arr)

# Deletion
arr.remove(20)
print("After deletion:", arr)

# Search
x = 30
if x in arr:
    print("Element found")
else:
    print("Element not found")
