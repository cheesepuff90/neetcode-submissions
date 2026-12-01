class Solution:
    def findMin(self, nums: List[int]) -> int:
        i, j = 0, len(nums) - 1
        ans = float("inf")

        while i <= j:
            mid = (i + j) // 2
            mNum, iNum, jNum = nums[mid], nums[i], nums[j]

            if iNum < jNum:
                ans = min(ans, iNum)
                break
            
            if mNum > jNum:
                i = mid + 1
            else:
                ans = min(ans, mNum)
                j = mid - 1
        
        return ans