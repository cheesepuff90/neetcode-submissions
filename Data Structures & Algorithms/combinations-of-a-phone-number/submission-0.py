class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        hm = {2: ['A', 'B', 'C'],
        3: ['D', 'E', 'F'],
        4: ['G', 'H', 'I'],
        5: ['J', 'K', 'L'],
        6: ['M', 'N', 'O'],
        7: ['P', 'Q', 'R', 'S'],
        8: ['T', 'U', 'V'],
        9: ['W', 'X', 'Y', 'Z']}

        ans = []
        if len(digits) == 0:
            return ans

        def dfs(temp, idx):
            if len(temp) == len(digits):
                ans.append(temp.copy())
                return
            if idx >= len(digits):
                return
            
            for char in hm[int(digits[idx])]:
                temp.append(char.lower())
                dfs(temp, idx + 1)
                temp.pop()

        dfs([], 0)

        for i, lst in enumerate(ans):
            ans[i] = ''.join(lst)

        return ans