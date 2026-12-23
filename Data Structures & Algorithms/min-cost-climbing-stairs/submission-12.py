from functools import cache
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if len(cost)==0 or len(cost)==1:
            return 0

        @cache
        def min_cost(i):
            if i == 0:
                return 0
            elif i == 1:
                return 0
            elif 2 <= i <= len(cost):
                return min(min_cost(i-1)+cost[i-1], min_cost(i-2)+cost[i-2])
        
        return min_cost(len(cost))