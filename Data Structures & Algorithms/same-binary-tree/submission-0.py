# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Break(Exception):
    pass

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        self.ans = True
        
        def dfs(r1, r2):
            if not r1 and not r2:
                return
            elif not r1 or not r2:
                self.ans = False
                raise Break()

            if r1.val != r2.val:
                self.ans = False
                raise Break()

            dfs(r1.left, r2.left)
            dfs(r1.right, r2.right)

        
        try:
            dfs(p, q)
        except Break:
            pass

        return self.ans