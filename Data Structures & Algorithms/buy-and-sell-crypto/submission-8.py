class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_p = 0
        i = 0
        for j in range(1, len(prices)):
            if prices[j] < prices[i]:
                i = j
            else:
                max_p = max(max_p, prices[j] - prices[i])
        return max_p