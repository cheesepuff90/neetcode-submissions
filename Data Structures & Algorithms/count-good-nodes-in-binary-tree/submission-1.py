# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.ans = 0
        
        def dfs(node, curMax):
            if not node:
                return 
            
            if node.val >= curMax:
                self.ans += 1

            dfs(node.left, max(node.val, curMax))
            dfs(node.right, max(node.val, curMax))
            
        
        dfs(root, root.val)
        return self.ans