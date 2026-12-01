"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        hm = {None: None}

        cur = head
        while cur:
            copy = cur
            hm[copy] = Node(copy.val)
            cur = cur.next

        
        cur = head
        while cur:
            copy = hm[cur]
            copy.next = hm[cur.next]
            copy.random = hm[cur.random]
            cur = cur.next
            
        return hm[head]