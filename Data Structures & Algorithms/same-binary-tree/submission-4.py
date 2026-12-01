# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pQ, qQ = deque(), deque()
        pQ.append(p)
        qQ.append(q)

        while pQ and qQ:
            for _ in range(len(pQ)):
                curP = pQ.popleft()
                curQ = qQ.popleft()

                if curP is None and curQ is None:
                    continue
                if curP is None or curQ is None or curP.val != curQ.val:
                    return False

                pQ.append(curP.left)
                pQ.append(curP.right)
                qQ.append(curQ.left)
                qQ.append(curQ.right)
        
        return True