class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hm = {}
        l = 0
        ans = 0

        for r, c in enumerate(s):
            hm[c] = hm.get(c, 0) + 1

            while r - l + 1 - max(hm.values()) > k:
                hm[s[l]] -= 1
                l += 1
            ans = max(ans, r - l + 1)

        return ans