class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hm = {}
        ret = 0
        l = 0

        for r in range(len(s)):
            hm[s[r]] = hm.get(s[r], 0) + 1

            while l < r and r-l+1 - max(hm.values()) > k:
                hm[s[l]] -= 1
                l += 1
            
            ret = max(ret, r - l + 1)
        
        return ret