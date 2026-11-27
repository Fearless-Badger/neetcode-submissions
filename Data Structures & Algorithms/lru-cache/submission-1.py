class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.left = Node(0,0)  # LRU
        self.right = Node(0,0) # most recent
        self.cap = capacity
        self.hmap = {} # map keys to nodes
        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node): # remove any node
        prev = node.prev
        nxt  = node.next
        prev.next = nxt
        nxt.prev = prev
        node.prev = node.next = None

    def insert(self, node): # insert at right
        prev = self.right.prev
        next = self.right
        prev.next = next.prev = node
        node.next = next
        node.prev = prev

    def get(self, key: int) -> int:
        if key in self.hmap:
            self.remove(self.hmap[key])
            self.insert(self.hmap[key])
            return self.hmap[key].val
        return -1


    def put(self, key: int, value: int) -> None: # map key to val       
        if key in self.hmap:
            self.remove(self.hmap[key])
        self.hmap[key] = Node(key, value)
        self.insert(self.hmap[key])

        if len(self.hmap) > self.cap:
            rm = self.left.next
            self.remove(rm)
            del self.hmap[rm.key]


    