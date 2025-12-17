data = [
    ("Amit", 22),
    ("Riya", 20),
    ("Amit", 18),
    ("Riya", 25)
]

data.sort(key=lambda x: (x[0], x[1]))

print(data)
