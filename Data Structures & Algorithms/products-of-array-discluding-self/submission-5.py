class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totalProd = 1
        numZeros = 0

        for num in nums:
            if num:
                totalProd *= num
            if num == 0:
                numZeros += 1

        ans = [0] * len(nums)
        if numZeros > 1:
            return ans

        if numZeros:
            for i, num in enumerate(nums):
                if num == 0:
                    ans[i] = totalProd

        else: 
            for i, num in enumerate(nums):
                ans[i] = totalProd // num

        return ans