# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        cur = head

        while cur:
            length += 1
            cur = cur.next
        
        target = length - n

        node = ListNode()
        dummy = node
        cur = head

        for _ in range(target):
            dummy.next = cur
            cur = cur.next
            dummy = dummy.next

        dummy.next = cur.next

        return node.next