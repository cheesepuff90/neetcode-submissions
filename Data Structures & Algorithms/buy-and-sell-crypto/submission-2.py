class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ret = 0

        for i in range(len(prices)-1):
            j = i + 1

            while j < len(prices):
                ret = max(ret, prices[j] - prices[i])
                j += 1
        
        return ret