class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hm = {}
        ans = 0

        for num in nums:
            if num not in hm:
                hm[num] = hm.get(num-1, 0) + hm.get(num+1, 0) + 1
                hm[num-hm.get(num-1, 0)] = hm[num]
                hm[num+hm.get(num+1, 0)] = hm[num]
                ans = max(ans, hm[num])

        return ans