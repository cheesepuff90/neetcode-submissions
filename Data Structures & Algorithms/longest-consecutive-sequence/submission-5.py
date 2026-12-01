class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSets = set(nums)
        maxLen = 0

        for num in numSets:
            if num - 1 not in numSets:
                length = 1

                while num + length in numSets:
                    length += 1
                
                maxLen = max(maxLen, length)


        return maxLen