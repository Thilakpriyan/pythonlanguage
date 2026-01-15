class Node:
    def __init__(self,data):
         self.data=data
         self.pointer=None
class LinkedList:
    def __init__(self):
        self.head=None
    def add(self,data):
        newNode=Node(data)
        if self.head is None:
            self.head=newNode
        else:
            cur =self.head
            while cur.pointer is not None:
                cur=cur.pointer
            cur.pointer=newNode
    def print(self):
        cur=self.head
        while cur is not None:
            print(cur.data)
            cur=cur.pointer

linkedlist=LinkedList()
linkedlist.add(1)
linkedlist.add(2)
linkedlist.print()