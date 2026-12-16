from turtle import left, right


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
    def level_order(self,root):
        if root is None:
            return
        queue = [self.root]
        while queue:
            node = queue.pop(0)
            print(node.data,end=" ")
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    def count_nodes(self,root):
        if root is None:
            return 0
        left=self.count_nodes(root.left)
        right=self.count_nodes(root.right)
        return 1+left+right
    def sum_of_all_nodes(self,root):
        if root is None:
            return 0
        left=self.sum_of_all_nodes(root.left)
        right=self.sum_of_all_nodes(root.right)
        return root.data+left+right
    count_leaf=0
    def count_leaf_nodes(self,root):
        if root.left is None and root.right is None:
            self.count_leaf+=1
            return 0
        left=self.count_leaf_nodes(root.left)
        right=self.count_leaf_nodes(root.right)
        return self.count_leaf
    count_non_leaf=0
    #count non leaf Nodes
    def non_leaf(self,root):
        if root is None:
            return 0
        if root.left is None and root.right is None:
            return 0
        left = self.non_leaf(root.left)
        right = self.non_leaf(root.right)
        return 1+left+right
#Max element in tree
    def Max_element(self,root):
        if root is None:
            return float('-inf')
        left = self.Max_element(root.left)
        right = self.Max_element(root.right)
        return  max(root.data,left,right)
#min element in tree
    def Min_element(self,root):
        if root is None:
            return float('inf')
        left = self.Min_element(root.left)
        right = self.Min_element(root.right)
        return  min(root.data,left,right)
    
    def Count_the_Even_Valued_Nodes(self,root):
        if root is None:
            return 0
        left = self.Count_the_Even_Valued_Nodes(root.left)
        right = self.Count_the_Even_Valued_Nodes(root.right)
        if root.data % 2 == 0:
            return 1 + left + right
        else:
            return left + right
    def Find_the_Maximum_Depth(self,root):
        if root is None:
            return 0
        left = self.Find_the_Maximum_Depth(root.left)
        right = self.Find_the_Maximum_Depth(root.right)
        return 1 + max(left, right)
    def Search_an_Element_in_a_Binary_Tree(self,root,target):
        if root is None:
            return False
        if root.data == target:
            return True
        left = self.Search_an_Element_in_a_Binary_Tree(root.left, target)
        right = self.Search_an_Element_in_a_Binary_Tree(root.right, target)
        return left or right
obj=BinaryTree()
obj.insert(10)
obj.insert(20)
obj.insert(30)
obj.insert(40)
obj.insert(50)
# obj.inorder(obj.root)
obj.level_order(obj.root)
print("Number of nodes:", obj.count_nodes(obj.root))
print("Sum of all nodes:", obj.sum_of_all_nodes(obj.root))
print("Number of leaf nodes:", obj.count_leaf_nodes(obj.root))
print("Number of non-leaf nodes:", obj.non_leaf(obj.root))
print("Maximum element:", obj.Max_element(obj.root))
print("Minimum element:", obj.Min_element(obj.root))
print("Number of even-valued nodes:", obj.Count_the_Even_Valued_Nodes(obj.root))
print("Maximum depth:", obj.Find_the_Maximum_Depth(obj.root))
print("Is 30 in the tree?", obj.Search_an_Element_in_a_Binary_Tree(obj.root, 30))