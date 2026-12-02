class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        numdict = defaultdict(list)

        for i, num in enumerate(nums):
            numdict[num].append(i)

        nums.sort()

        i, j = 0, len(nums) - 1

        while i < j:
            curr = nums[i] + nums[j]

            if curr > target:
                j -= 1
            elif curr < target:
                i += 1
            else:
                idx1, idx2 = min(numdict[nums[i]][0], numdict[nums[j]][-1]), max(numdict[nums[i]][0], numdict[nums[j]][-1])
                return [idx1, idx2]