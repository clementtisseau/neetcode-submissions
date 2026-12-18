class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(len(prices)-1):
            b = prices[i]
            if i>0 and b>=prices[i-1]:  # you won't be able to do any better
                continue
            for j in range(i+1, len(prices)):
                s = prices[j]
                if s<=b:
                    continue
                else:
                    profit = max(profit, s-b)
        
        return profit