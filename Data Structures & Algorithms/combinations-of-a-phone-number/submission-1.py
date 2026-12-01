class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        hm = {2: "ABC", 3: "DEF", 4: "GHI", 5: "JKL", 6: "MNO", 7: "PQRS", 8: "TUV", 9: "WXYZ"}

        ans = []
        if not digits:
            return ans

        def dfs(temp, idx):
            if idx == len(digits):
                ans.append(''.join(temp))
                return
            
            curNum = digits[idx]

            curStr = hm[int(curNum)]

            for c in curStr:
                temp.append(c.lower())
                dfs(temp, idx + 1)
                temp.pop()
        
        dfs([], 0)
        return ans
