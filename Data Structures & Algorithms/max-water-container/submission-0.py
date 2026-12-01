class Solution:
    def maxArea(self, heights: List[int]) -> int:
        curVol = 0
        i, j = 0, len(heights) - 1

        while i < j:
            tempVol = min(heights[i], heights[j]) * (j - i)

            curVol = max(curVol, tempVol)
            
            if heights[i] < heights[j]:
                i += 1
            elif heights[i] > heights[j]:
                j -= 1
            else:
                i += 1
                
        
        return curVol