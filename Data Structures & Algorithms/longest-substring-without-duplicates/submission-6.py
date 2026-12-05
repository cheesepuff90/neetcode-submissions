class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        ret = 0
        hm = {}
        
        while r < len(s):
            if s[r] in hm:
                l = max(hm[s[r]] + 1, l)
            
            hm[s[r]] = r
            r += 1
            ret = max(ret, r-l)
        
        return ret