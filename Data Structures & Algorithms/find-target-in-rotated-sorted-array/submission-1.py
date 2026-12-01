class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            mNum, lNum, rNum = nums[mid], nums[l], nums[r]
            if mNum == target:
                return mid
            
            if lNum <= mNum:
                if target >= lNum and target <= mNum:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if target >= mNum and target <= rNum:
                    l = mid + 1
                else:
                    r = mid - 1
        return -1