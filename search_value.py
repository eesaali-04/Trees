'''Search for a Value
Task: Check if a specific value exists in the tree.
Input: A tree and a target value key (e.g., Search for 5).
Goal: Search(5) -> True. Search(100) -> False.
Logic (Give If Needed):
Base Case 1: If root is None, return False.
Base Case 2: If root.data == key, return True.
Recursive Step: Return search(root.left) or search(root.right).'''


class Tree:
    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None

    def search(root, key):
        if root is None:
            return False
        if root.value == key:
            return True
        else:
            return Tree.search(root.left, key) or Tree.search(root.right, key)
        
        
root = Tree(34)
root.left = Tree(23)
root.right = Tree(19)
root.right.left = Tree(14)
key = int(input('What is the target Value: '))
element_found = Tree.search(root, key)
print(element_found)