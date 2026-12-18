class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        i = 0
        for j in range(1, len(prices)):
            b = prices[i]
            s = prices[j]
            if s<=b:
                i = j
            else:
                profit = max(profit, s-b)
        
        return profit