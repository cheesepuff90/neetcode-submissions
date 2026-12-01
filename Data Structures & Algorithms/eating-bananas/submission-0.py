class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        i, j = 1, max(piles)
        curMax = 0

        while i <= j:
            totalTime = 0
            mid = (i + j) // 2

            for pile in piles:
                totalTime += math.ceil(pile / mid)
            
            if totalTime <= h:
                curMax = mid
                j = mid - 1
            elif totalTime > h:
                i = mid + 1
        
        return curMax