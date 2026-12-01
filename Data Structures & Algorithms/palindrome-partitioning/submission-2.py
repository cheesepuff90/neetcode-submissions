class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ans = []

        def dfs(temp, l, r):
            if r == len(s):
                if l == r:
                    ans.append(temp.copy())
                return
            
            if self.palindrome(s, l, r):
                temp.append(s[l: r + 1])
                dfs(temp, r + 1, r + 1)
                temp.pop()
            
            dfs(temp, l, r + 1)

        dfs([], 0, 0)
        return ans

    
    def palindrome(self, s, l, r):
        while l <= r:
            if s[l] != s[r]:
                return False
            
            l += 1
            r -= 1
        
        return True