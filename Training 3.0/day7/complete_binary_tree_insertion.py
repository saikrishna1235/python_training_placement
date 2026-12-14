class Tree:
    def __init__(self,d):
        self.data=d
        self.left=None
        self.right=None
class BinaryTree:
    def __init__(self):
        self.root=None
        self.queue=[]
    def insert(self,data):
        Newnode=Tree(data)
        if self.root is None:
            self.root=Newnode
            self.queue.append(self.root)
            return
        parent=self.queue[0]  #400
        if parent.left is None:
            parent.left=Newnode
            self.queue.append(parent.left)
        elif parent.right is None:
            parent.right=Newnode
            self.queue.append(parent.right)
            self.queue.pop(0) 
    def inorder(self,root):
        if root==None:
            return
        self.inorder(root.left)
        print(root.data,end=" ")
        self.inorder(root.right)
obj=BinaryTree()
obj.insert(10)
obj.insert(20)
obj.insert(30)
obj.insert(40)
obj.inorder(obj.root)