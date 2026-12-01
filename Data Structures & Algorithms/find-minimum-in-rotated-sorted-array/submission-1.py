class Solution:
    def findMin(self, nums: List[int]) -> int:
        i, j = 0, len(nums) - 1
        ans = nums[0]

        while i <= j:
            mid = (i + j) // 2
            curI, curJ, curM = nums[i], nums[j], nums[mid]

            if curI < curJ:
                ans = min(ans, curI)
                break

            ans = min(ans, curM)
            if curM >= curI:
                i = mid + 1
            else:
                j = mid - 1

        return ans