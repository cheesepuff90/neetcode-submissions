class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        
        for i, price in enumerate(prices):
            nextStart = i + 1

            while nextStart < len(prices):
                cur = prices[nextStart] - price
                ans = max(ans, cur)
                nextStart += 1
        
        return ans