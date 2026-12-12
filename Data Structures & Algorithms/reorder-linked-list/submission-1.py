# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, head):
        curr = head
        prev = None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
            
        return prev

    def reorderList(self, head: Optional[ListNode]) -> None:
        node1, node2 = ListNode(), ListNode()
        dummy1, dummy2 = node1, node2

        len, curr = 0, head

        while curr:
            len += 1
            curr = curr.next

        firstRange = math.ceil(len/2)
        curr = head

        for _ in range(firstRange):
            dummy1.next = curr
            curr = curr.next
            dummy1 = dummy1.next
        
        node2.next = curr
        dummy1.next = None

        first, second = node1.next, self.reverse(node2.next)

        while first and second:
            tmp1, tmp2 = first.next, second.next

            first.next = second
            second.next = tmp1

            first, second = tmp1, tmp2
