# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        num1, num2 = 0, 0
        cur1, cur2 = l1, l2

        digit = 1

        while cur1:
            num1 += cur1.val * digit
            digit *= 10
            cur1 = cur1.next
        
        digit = 1

        while cur2:
            num2 += cur2.val * digit
            digit *= 10
            cur2 = cur2.next

        new = num1 + num2

        node = ListNode()

        if new == 0:
            return node
            
        dummy = node

        while new > 0:
            dummy.next = ListNode(new%10)
            new = new // 10
            dummy = dummy.next

        return node.next