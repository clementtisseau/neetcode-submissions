class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(len(prices)-1):
            b = prices[i]
            s = prices[i+1]
            if s<=b:    # no point in buying at b, when we can buy at s
                # we can only hold one share, so we just shouldn't buy now
                continue
            else:       # s>b: we should buy at b and sell at s
                profit += s-b
        
        return profit

                    
