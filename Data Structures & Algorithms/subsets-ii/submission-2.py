class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []

        def dfs(temp, idx):
            if idx == len(nums):
                ans.append(temp.copy())
                return

            temp.append(nums[idx])
            dfs(temp, idx + 1)
            temp.pop()

            while idx + 1 < len(nums) and nums[idx] == nums[idx + 1]:
                idx += 1
            
            dfs(temp, idx + 1)
        
        dfs([], 0)
        return ans