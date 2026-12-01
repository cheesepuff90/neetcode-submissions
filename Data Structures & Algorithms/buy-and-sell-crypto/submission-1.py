class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        ans = 0

        while r < len(prices):
            rPrice, lPrice = prices[r], prices[l]

            if rPrice < lPrice:
                l = r
            else:
                ans = max(ans, rPrice - lPrice)

            
            r += 1
        
        return ans