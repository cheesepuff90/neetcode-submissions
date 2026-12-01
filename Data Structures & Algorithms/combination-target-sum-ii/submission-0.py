class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        ans = []

        def dfs(idx, curSum, temp):
            if curSum == target:
                ans.append(temp.copy())
                return
            
            if curSum > target or idx == len(candidates):
                return

            temp.append(candidates[idx])
            dfs(idx+1, curSum+candidates[idx], temp)

            temp.pop()

            while (idx + 1 < len(candidates) and candidates[idx] == candidates[idx+1]):
                idx += 1
            
            dfs(idx +1, curSum, temp)

        dfs(0, 0, [])
        return ans