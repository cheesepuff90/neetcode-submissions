# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Aborted(Exception):
    pass

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.ans = True

        def dfs(node):
            if not node:
                return 0
            if not self.ans:
                raise Aborted()
            
            left = dfs(node.left)
            right = dfs(node.right)

            if abs(left - right) > 1:
                self.ans = False

            return 1 + max(left, right)
        
        try:
            dfs(root)
        except Aborted:
            pass
            
        return self.ans