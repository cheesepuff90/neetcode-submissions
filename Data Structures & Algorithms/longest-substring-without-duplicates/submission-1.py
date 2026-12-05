class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        cursub = set()
        maxlen = 0

        l, r = 0, 0

        while r < len(s):
            if s[r] in cursub:
                while s[r] in cursub:
                    cursub.remove(s[l])
                    l += 1
            cursub.add(s[r])

            maxlen = max(maxlen, r - l+1)
            r += 1
        
        return maxlen
        