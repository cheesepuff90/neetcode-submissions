class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        ans = []

        def dfs(temp):
            if len(temp) == len(nums):
                ans.append(temp.copy())
                return
            
            for num in nums:
                if num not in temp:
                    temp.append(num)
                    dfs(temp)
                    temp.pop()
                


        
        dfs([])

        return ans