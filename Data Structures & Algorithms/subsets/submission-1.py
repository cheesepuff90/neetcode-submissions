class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []

        def dfs(temp, idx):
            if idx == len(nums):
                ans.append(temp.copy())
                return
            
            temp.append(nums[idx])
            dfs(temp, idx + 1)
            temp.pop()
            dfs(temp, idx + 1)
        
        dfs([], 0)
        return ans