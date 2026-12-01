class Node:
    def __init__(self, key = 0, val = 0):
        self.val = val
        self.key = key

        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hm = {}

        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left

    def get(self, key: int) -> int:
        if key in self.hm:
            self.delete(self.hm[key])
            self.insert(self.hm[key])
            return self.hm[key].val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.hm:
            self.delete(self.hm[key])
        
        self.hm[key] = Node(key, value)
        self.insert(self.hm[key])

        if len(self.hm) > self.capacity:
            lru = self.left.next
            self.delete(lru)
            del self.hm[lru.key]

    def insert(self, node):
        pre, nxt = self.right.prev, self.right
        pre.next = nxt.prev = node
        node.prev, node.next = pre, nxt

    def delete(self, node):
        tl, tr = node.prev, node.next
        tl.next, tr.prev = tr, tl