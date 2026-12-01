class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hm = {}

        self.left, self.right = ListNode(0, 0), ListNode(0, 0)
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
        self.hm[key] = ListNode(key, value)
        self.insert(self.hm[key])

        if len(self.hm) > self.capacity:
            temp = self.left.next
            self.delete(temp)
            del self.hm[temp.key]
    
    def insert(self, node):
        prev, next = self.right.prev, self.right
        prev.next = next.prev = node
        node.next, node.prev = next, prev
    
    def delete(self, node):
        prev, next = node.prev, node.next
        prev.next, next.prev = next, prev