class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        ans = []

        def dfs(temp, curSum, idx):
            if curSum == target:
                ans.append(temp.copy())
                return
            elif curSum > target or idx == len(candidates):
                return
            
            temp.append(candidates[idx])
            curSum += candidates[idx]
            dfs(temp, curSum, idx + 1)

            temp.pop()
            curSum -= candidates[idx]

            while idx + 1 < len(candidates) and candidates[idx + 1] == candidates[idx]:
                idx += 1
            
            dfs(temp, curSum, idx + 1)


        
        dfs([], 0, 0)

        return ans