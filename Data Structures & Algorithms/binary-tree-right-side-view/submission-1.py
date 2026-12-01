# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        levels = []
        ans = []

        if not root:
            return ans
            
        q = deque([root])

        while q:
            temp = []
            for _ in range(len(q)):
                cur = q.popleft()
                temp.append(cur.val)

                if cur.left:
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)

            
            levels.append(temp)
        
        for level in levels:
            ans.append(level[-1])
        

        return ans