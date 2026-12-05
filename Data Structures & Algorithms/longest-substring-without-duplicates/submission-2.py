class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        curset = set()
        ret = 0
        
        while r < len(s):
            if s[r] in curset:
                while s[r] in curset:
                    curset.remove(s[l])
                    l += 1
            
            curset.add(s[r])
            r += 1
            ret = max(ret, r-l)
        
        return ret