class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = [[] for _ in range(len(nums) + 1)]

        numdict = {}

        for num in nums:
            numdict[num] = numdict.get(num, 0) + 1
        
        for key, value in numdict.items():
            frequency[value].append(key)

        ans = []

        for i in range(len(frequency) - 1, -1, -1):
            for item in frequency[i]:
                ans.append(item)
                if len(ans) == k:
                    return ans