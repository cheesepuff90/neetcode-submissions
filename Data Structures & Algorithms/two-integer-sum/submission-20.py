class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numdict = {}

        for i, num in enumerate(nums):
            sub = target - num

            if sub in numdict:
                return [numdict[sub], i]
                
            numdict[num] = i

        return