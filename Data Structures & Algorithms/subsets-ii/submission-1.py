class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        self.ans = []

        def dfs(temp, i):
            if i == len(nums):
                self.ans.append(temp.copy())
                return
            
            temp.append(nums[i])
            dfs(temp, i + 1)
            temp.pop()
            
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            dfs(temp, i + 1)

        
        dfs([], 0)
        return self.ans