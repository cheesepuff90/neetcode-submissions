class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curmin = prices[0]
        ret = 0

        for num in prices:
            if num - curmin > 0:
                ret = max(ret, num-curmin)
            curmin = min(curmin, num)
        
        return ret