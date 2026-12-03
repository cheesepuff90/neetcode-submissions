class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hm = defaultdict(int)
        ans = 0

        for num in nums:
            if not hm[num]:
                
                hm[num] = hm[num-1] + hm[num+1] + 1
                hm[num-hm[num-1]] = hm[num]
                hm[num+hm[num+1]] = hm[num]

                ans = max(ans, hm[num])

        return ans