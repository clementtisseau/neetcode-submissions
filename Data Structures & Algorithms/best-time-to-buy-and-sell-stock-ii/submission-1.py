class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(len(prices)-1):
            b = prices[i]
            s = prices[i+1]
            if b < s:
                profit += s-b
        
        return profit
