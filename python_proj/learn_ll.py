import collections

class Node:
    def __init__(self,data,next):
        self.data=data
        self.next=next


l1=Node(10,None)
print(l1.next,l1.data)
l1.data=5
l1.next=None

print(l1.data,l1.next)
