# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode()
        ans = dummy
        carry = 0

        while l1 and l2:
            curSum = l1.val + l2.val + carry
            
            if curSum >= 10:
                carry = 1
                curSum -= 10
            else:
                carry = 0
            
            ans.next = ListNode(curSum)
            ans = ans.next

            l1 = l1.next
            l2 = l2.next

        while l1:
            curSum = l1.val + carry
            if curSum >= 10:
                carry = 1
                curSum -= 10
            else:
                carry = 0
            
            ans.next = ListNode(curSum)
            ans = ans.next
            l1 = l1.next

        while l2:
            curSum = l2.val + carry
            if curSum >= 10:
                carry = 1
                curSum -= 10
            else:
                carry = 0
            
            ans.next = ListNode(curSum)
            ans = ans.next
            l2 = l2.next

        if carry == 1:
            ans.next = ListNode(1)
            ans = ans.next
        
        return dummy.next
