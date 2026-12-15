# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, head):
        cur = head
        prev = None

        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp

        return prev

    def reorderList(self, head: Optional[ListNode]) -> None:
        length = 0
        cur = head

        while cur:
            length += 1
            cur = cur.next
        
        firstRange = math.ceil(length/2)
        cur = head

        for _ in range(firstRange - 1):
            cur = cur.next

        secondHalf = cur.next
        secondHalf = self.reverse(secondHalf)
        cur.next = None

        firstHalf = head

        while firstHalf and secondHalf:
            tmp1, tmp2 = firstHalf.next, secondHalf.next
            firstHalf.next = secondHalf
            secondHalf.next = tmp1

            firstHalf = tmp1
            secondHalf = tmp2