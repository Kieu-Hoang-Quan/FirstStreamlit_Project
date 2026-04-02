from collections import deque


class Node:
    def __init__(self, data):
        self.name = data;
        self.left = None
        self.right = None


def create_tree():
    x = int(input("Enter the value of the root node (enter -1 for no tree): "))
    if x == -1:
        return None
    root = Node(x)
    q = deque()
    q.append(root)
    while q:
        p = q.popleft()
        # Handling the left child
        l_val = int(input("Enter the left child of " + str(p.name) + ": "))
        if l_val != -1:
            t = Node(l_val)
            p.left = t
            q.append(t)

        # Handling the right child
        r_val = int(input("Enter the right child of " + str(p.name) + ": "))
        if r_val != -1:
            t = Node(r_val)
            p.right = t
            q.append(t)
    return root


root = create_tree()

if root:
    print(f"Tree created successfully! The root node is {root.name}.")
else:
    print("No tree was created.")