class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        ans = []

        def dfs(temp, cur):
            if (len(temp) == k):
                ans.append(temp.copy())
                return
            if cur > n:
                return

            temp.append(cur)
            dfs(temp, cur + 1)
            temp.pop()
            dfs(temp, cur + 1)
            

        dfs([], 1)
        return ans