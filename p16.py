class Node:
    def __init__(self, v):
        self.v = v
        self.l = None
        self.r = None

def insert(t, v):
    if not t: return Node(v)
    if v < t.v: t.l = insert(t.l, v)
    else: t.r = insert(t.r, v)
    return t

def search(t, v):
    if not t or t.v == v: return t
    return search(t.l, v) if v < t.v else search(t.r, v)

def delete(t, v):
    if not t: return t
    if v < t.v: t.l = delete(t.l, v)
    elif v > t.v: t.r = delete(t.r, v)
    else:
        if not t.l: return t.r
        if not t.r: return t.l
        p = t.r
        while p.l: p = p.l
        t.v = p.v
        t.r = delete(t.r, p.v)
    return t

# Test
root = None
for x in [50, 30, 70, 20, 40]:
    root = insert(root, x)

print("Search 40:", search(root, 40) != None)
root = delete(root, 30)
