class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []

        def dfs(temp, i):
            if sum(temp) == target:
                ans.append(temp.copy())
                return
            if sum(temp) > target or i >= len(nums):
                return
            
            temp.append(nums[i])
            dfs(temp, i)
            temp.pop()
            dfs(temp, i + 1)

        dfs([], 0)
        return ans