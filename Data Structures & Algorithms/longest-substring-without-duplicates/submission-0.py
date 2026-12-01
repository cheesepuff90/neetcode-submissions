class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        curSet = set()
        curMax = 0

        for r in range(len(s)):
            while s[r] in curSet:
                curSet.remove(s[l])
                l += 1
            curSet.add(s[r])
            curMax = max(curMax, r - l + 1)
        return curMax