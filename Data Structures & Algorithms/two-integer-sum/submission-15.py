class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sumdict = dict()

        for i, n in enumerate(nums):
            sumdict[n] = i

        
        for i, n in enumerate(nums):
            subtarget = target - n

            if subtarget in sumdict and sumdict[subtarget] != i:
                return [i, sumdict[subtarget]]