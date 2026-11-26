# ==========================================
# NODE CLASS
# Represents each element (box) of the tree
# ==========================================
class Node:
    def __init__(self, data):
        self.data = data      # Value stored in the node
        self.left = None      # Pointer to the left child (smaller values)
        self.right = None     # Pointer to the right child (larger values)


# ==========================================
# BINARY TREE CLASS
# Manages the root and tree operations
# ==========================================
class BinaryTree:
    def __init__(self):
        self.root = None  # Tree starts empty

    # Main method to insert a new value
    def insert(self, data):
        newNode = Node(data)

        if self.isEmpty():
            self.root = newNode
            return
        
        self.insertRecursive(self.root, newNode)

    # Recursive method to find the correct position and insert the node
    def insertRecursive(self, currentNode, newNode):
        if newNode.data < currentNode.data:
            if currentNode.left is None:
                currentNode.left = newNode
            else:
                self.insertRecursive(currentNode.left, newNode)
        else:
            if currentNode.right is None:
                currentNode.right = newNode
            else:
                self.insertRecursive(currentNode.right, newNode)

    # Checks if the tree is empty
    def isEmpty(self):
        return self.root == None

    # 1. Pre-order traversal: Root -> Left -> Right
    def preOrder(self, node):
        if node:
            print(node.data, end=" ")
            self.preOrder(node.left)
            self.preOrder(node.right)

    # 2. In-order traversal: Left -> Root -> Right
    def inOrder(self, node):
        if node:
            self.inOrder(node.left)
            print(node.data, end=" ")
            self.inOrder(node.right)

    # 3. Post-order traversal: Left -> Right -> Root
    def postOrder(self, node):
        if node:
            self.postOrder(node.left)
            self.postOrder(node.right)
            print(node.data, end=" ")


# ==========================================
# TESTS AND EXECUTION
# ==========================================
if __name__ == "__main__":
    tree = BinaryTree()
    tree.insert(8)
    tree.insert(3)
    tree.insert(10)
    tree.insert(1)
    tree.insert(6)
    tree.insert(14)

    print("Pre-order traversal:")
    tree.preOrder(tree.root)
    print("\n")

    print("In-order traversal:")
    tree.inOrder(tree.root)
    print("\n")

    print("Post-order traversal:")
    tree.postOrder(tree.root)
    print("\n")