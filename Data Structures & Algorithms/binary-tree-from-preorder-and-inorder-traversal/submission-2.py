# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        hm = {val: idx for idx, val in enumerate(inorder)}
        self.preVal = 0

        def dfs(l, r):
            if l > r:
                return None
            
            curPre = preorder[self.preVal]
            self.preVal += 1
            mid = hm[curPre]
            node = TreeNode(curPre)

            node.left = dfs(l, mid - 1)
            node.right = dfs(mid + 1, r)

            return node
        
        

        return dfs(0, len(preorder) - 1)