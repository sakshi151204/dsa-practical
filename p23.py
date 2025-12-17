# Kruskal's Algorithm

edges = [
    (1, 2, 1),
    (1, 3, 3),
    (2, 3, 2),
    (2, 4, 4),
    (3, 4, 5)
]

# Sort edges by weight
edges.sort(key=lambda x: x[2])

parent = {}

# Find function
def find(v):
    if parent[v] == v:
        return v
    return find(parent[v])

# Union function
def union(u, v):
    parent[find(u)] = find(v)

# Make set
for i in range(1, 5):
    parent[i] = i

print("Edge : Weight")

# Kruskal logic
for u, v, w in edges:
    if find(u) != find(v):
        union(u, v)
        print(u, "-", v, ":", w)
