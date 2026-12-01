class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []

        def dfs(temp, op, pp):
            if op == n and pp == n:
                ans.append(''.join(temp))
                return
            
            if op < n:
                temp.append("(")
                dfs(temp, op + 1, pp)
                temp.pop()
            
            if pp < op:
                temp.append(")")
                dfs(temp, op, pp + 1)
                temp.pop()

        dfs([], 0, 0)
        
        return ans