class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []

        def dfs(temp, curSum, i):
            if target == curSum:
                ans.append(temp.copy())
                return
            elif target < curSum or i == len(nums):
                return
            
            curSum += nums[i]
            temp.append(nums[i])
            dfs(temp, curSum, i)
            curSum -= nums[i]
            temp.pop()
            dfs(temp, curSum, i + 1)
            

        dfs([], 0, 0)

        return ans