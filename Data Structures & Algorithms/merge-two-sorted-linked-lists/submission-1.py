# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr1, curr2 = list1, list2
        node = ListNode()
        dummy = node

        while curr1 and curr2:
            if curr1.val > curr2.val:
                temp = curr2.next
                dummy.next = curr2
                dummy = curr2
                curr2 = temp
            else:
                temp = curr1.next
                dummy.next = curr1
                dummy = curr1
                curr1 = temp
        
        if curr1:
            dummy.next = curr1
        if curr2:
            dummy.next = curr2

        return node.next