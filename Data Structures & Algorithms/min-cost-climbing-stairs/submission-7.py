from functools import cache
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        n = len(cost)   # the number of levels before the top

        # i = 0 means we haven't taken any step yet
        # i = n-1 means there is one last step before the top
        # i = n means we are at the top

        @cache
        def min_cost(i):        # the minCost for attaining step i.
            nonlocal n
            if 0 <= i <= 1:
                return 0
            elif 2 <= i <= n:
                return min(cost[i-1]+min_cost(i-1), cost[i-2]+min_cost(i-2))
        
        return min_cost(n)