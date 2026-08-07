class Tree:
    def __init__(self,value):       
        self.right = None
        self.left = None
        self.value = value

    def count_nodes(root):
        if root is None:
            return 0
        
        else: 
            return 1 + Tree.count_nodes(root.left) + Tree.count_nodes(root.right)
        
root = Tree(18)
root.left = Tree(12)
root.right = Tree(3)
total_nodes = Tree.count_nodes(root)
print(f'The total number of nodes in the tree are: {total_nodes}')
        

        
