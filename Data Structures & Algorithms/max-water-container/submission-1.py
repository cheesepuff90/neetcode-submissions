class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i, j = 0, len(heights)-1
        curMax = 0

        while i < j:
            if heights[i] < heights[j]:
                curMax = max(curMax, heights[i] * (j-i))
                i += 1
            
            else:
                curMax = max(curMax, heights[j] * (j-i))
                j -= 1

        return curMax