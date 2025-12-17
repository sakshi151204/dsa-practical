class Node:
    def __init__(self, x):
        self.data = x
        self.left = None
        self.right = None

# Tree
root = Node(1)
root.left = Node(2)
root.right = Node(3)

# Inorder
def inorder(n):
    if n:
        inorder(n.left)
        print(n.data, end=" ")
        inorder(n.right)

# Preorder
def preorder(n):
    if n:
        print(n.data, end=" ")
        preorder(n.left)
        preorder(n.right)

# Postorder
def postorder(n):
    if n:
        postorder(n.left)
        postorder(n.right)
        print(n.data, end=" ")

print("Inorder:")
inorder(root)

print("\nPreorder:")
preorder(root)

print("\nPostorder:")
postorder(root)
