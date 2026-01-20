from collections import deque

# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.left: "Node | None" = None
        self.right: "Node | None" = None

    def __repr__(self):
        return f"Node({self.data})"


def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.data] + inorder(root.right)

def preorder(root):
    if root is None:
        return []
    return [root.data] + preorder(root.left) + preorder(root.right)

def postorder(root):
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.data]


def height(root):
    if root is None:
        return -1
    return 1 + max(height(root.left), height(root.right))


def levelorder(root):
    if root is None:
        return []
    q = deque([root])
    out = []
    while q:
        node = q.popleft()
        out.append(node.data)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return out


def build_tree_levelorder(values):
    if not values or values[0] is None:
        return None

    it = iter(values)
    root = Node(next(it))
    q = deque([root])

    for val in it:
        current = q.popleft()

        # left child
        if val is not None:
            current.left = Node(val)
            q.append(current.left)

        # right child (take next item if available)
        try:
            val = next(it)
        except StopIteration:
            break
        if val is not None:
            current.right = Node(val)
            q.append(current.right)

    return root



root = build_tree_levelorder([10, 5, 15, 3, 7, 12, 18])

# --- Results ---
print("In-order:", inorder(root))    
print("Pre-order:", preorder(root))     
print("Post-order:", postorder(root))  
print("Level-order:", levelorder(root)) 
print("Height (edges):", height(root))  