class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height)-1
        lmax, rmax = height[l], height[r]
        ans = 0

        while l <= r:
            if lmax < rmax:
                if height[l] < lmax:
                    ans += lmax - height[l]
                else:
                    lmax = max(lmax, height[l])
                l += 1
            else:
                if height[r] < rmax:
                    ans += rmax - height[r]
                else:
                    rmax = max(rmax, height[r])
                r -= 1
        
        return ans