class Node:

        def __init__(self, val, next=None, prev=None):
            self.element = val
            self.next = next
            self.prev = prev
        
        def get_element(self):
             return self.element
        
        def get_next(self):
             return self.next
        
        def get_prev(self):
             return self.previou

class Stack:

    def __init__(self, type=None):
        self.items = []
        self.type = type
    
    
    def push(self, elem):
        if not isinstance(elem, self.type):
             raise AttributeError(f"Only {self.type} elements can be inputed in {self.__class__.__name__}")
        self.items.append(elem)

    def pop(self):
        return self.items.pop()
    
    def peek(self):
        if len(self.items) == 0:
              return
        
        return self.items[0]
    
    def is_empty(self)
         return len(self.items) == 0
    

class DeQueue:
     
    def __init__(self, Node=None):
        head = Node
        tail = head
        size = 0
    
    def push_front(self, val):
         
         
    