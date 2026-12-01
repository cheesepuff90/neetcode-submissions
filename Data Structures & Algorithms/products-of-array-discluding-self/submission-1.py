class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = []

        for i in range(len(nums)):
            j = 0
            temp = 1
            while j < len(nums):
                if j != i:
                    temp *= nums[j]
                j += 1
            ans.append(temp)
        
        return ans