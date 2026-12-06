class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.lru = {}
        self.cap = capacity
        #least recently used left and most right
        self.leftNode, self.rightNode = Node(0,0), Node(0, 0)
        self.leftNode.next, self.rightNode.prev = self.rightNode, self.leftNode


        
    def remove(self, node):
        prev, nxt = node.prev, node.next 
        prev.next, nxt.prev = nxt, prev

    def insert(self, node): 
        prev, nex = self.rightNode.prev, self.rightNode
        prev.next= nex.prev = node
        node.prev, node.next = prev, self.rightNode 

    def get(self, key: int) -> int:
        if key in self.lru:
            self.remove(self.lru[key])
            self.insert(self.lru[key])
            return self.lru[key].val
        return -1    

    def put(self, key: int, value: int) -> None:
        if key in self.lru:
            self.remove(self.lru[key])
        self.lru[key] = Node(key, value)
        self.insert(self.lru[key])
        if(self.cap) < len(self.lru):
            del self.lru[self.leftNode.next.key]

            self.remove(self.leftNode.next)
        
        
