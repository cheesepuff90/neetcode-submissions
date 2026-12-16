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
        cur = head
        hm = {None: None}

        while cur:
            hm[cur] = Node(cur.val)
            cur = cur.next

        cur = head
        # node = Node(None)
        # dummy = node

        while cur:
            copy = hm[cur]
            copy.next = hm[cur.next]
            copy.random = hm[cur.random]
            cur = cur.next
            # dummy.next = copy
            # dummy = dummy.next
        
        # return cur.next
        return hm[head]
        
