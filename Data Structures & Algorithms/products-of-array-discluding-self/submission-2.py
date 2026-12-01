class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        forward = [0] * len(nums)
        backward = [0] * len(nums)
        ans = [0] * len(nums)

        forward[0] = backward[len(nums) - 1] = 1

        for i in range(1, len(nums)):
            forward[i] = forward[i - 1] * nums[i - 1]

        for j in range(len(nums) - 2, -1, -1):
            backward[j] = backward[j + 1] * nums[j + 1]
        
        for z in range(len(ans)):
            ans[z] = forward[z] * backward[z]
        
        return ans