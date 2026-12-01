class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        hm = {2: ['a', 'b', 'c'],
        3: ['d', 'e', 'f'],
        4: ['g', 'h', 'i'],
        5: ['j', 'k', 'l'],
        6: ['m', 'n', 'o'],
        7: ['p', 'q', 'r', 's'],
        8: ['t', 'u', 'v'],
        9: ['w', 'x', 'y', 'z']}

        ans = []

        def dfs(idx, temp):
            if idx == len(digits):
                copy = ''.join(temp)
                ans.append(copy)
                return
            
            for item in hm[int(digits[idx])]:
                temp.append(item)
                dfs(idx + 1, temp)
                temp.pop()
        
        if len(digits) == 0:
            return ans
            
        dfs(0, [])
        return ans