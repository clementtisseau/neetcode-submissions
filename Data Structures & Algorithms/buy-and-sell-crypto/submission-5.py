class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_p = 0
        i, j = 0, 1
        n = len(prices)-1

        while i<n and j<=n:
            if prices[i] > prices[j] and j<n:   # it means that there is a new all time low
                i = j
                j = j+1
            curr_p = prices[j]-prices[i]
            max_p = max(max_p, curr_p)
            if j ==n:
                i += 1
            else: 
                j += 1
        return max_p