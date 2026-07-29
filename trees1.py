class Tree:
    def __init__(self,value):
        self.value = value
        self.right = None
        self.left = None

    def inorder_traversal(self):
        if self.left:
            self.left.inorder_traversal()
        print(self.value, end = ' ')
        if self.right:
            self.right.inorder_traversal()

    def preorder_traversal(self):
        print(self.value, end = ' ')
        if self.left:
            self.left.preorder_traversal()
        if self.right:
            self.right.preorder_traversal()

    def postorder_traversal(self):
        if self.left:
            self.left.postorder_traversal()
        if self.right:
            self.right.postorder_traversal()

        print(self.value, end = ' ')

root = Tree(9)
root.left = Tree(7)
root.right = Tree(8)
root.left.left = Tree(4)
root.left.right = Tree(3)
root.right.left = Tree(5)
root.right.right = Tree(1)


print('Inorder traversal: ')
root.inorder_traversal()

print('\nPreorder traversal: ')
root.preorder_traversal()

print('\nPostorder traversal: ')
root.postorder_traversal()