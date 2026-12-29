# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        ans = 1

        leftmax = self.maxDepth(root.left) + ans
        rightmax = self.maxDepth(root.right) + ans

        return max(leftmax, rightmax)