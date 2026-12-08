class Node:
    def __init__(self,val):
        self.data = val
        self.addr = None

class CircularQueue:
    def __init__(self):
        self.front = None
        self.rear = None
    def enqueue(self,val):
        newNode = Node(val)
        if self.front is None:
            self.front = newNode
            self.rear = newNode
            newNode.addr = self.front
        else:
            self.rear.addr = newNode
            self.rear = newNode
            self.rear.addr = self.front