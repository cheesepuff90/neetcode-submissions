class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l, r = 0, 0
        start = 0
        length = float("inf")
        targetlen = len(t)

        hm = {}

        for i, c in enumerate(t):
            hm[c] = hm.get(c, 0) + 1


        while r < len(s):
            if s[r] in hm:
                if hm[s[r]] > 0:
                    targetlen -= 1
                hm[s[r]] -= 1

            while targetlen == 0:
                if r-l+1 < length:
                    start = l
                    length = r-l+1

                if s[l] in hm:
                    hm[s[l]] += 1
                    if hm[s[l]] > 0:
                        targetlen += 1
                
                l += 1
            
            r += 1

        if length == float("inf"):
            return ""
        
        return s[start:start+length]