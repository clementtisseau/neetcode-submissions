from functools import cache
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if len(cost)==0 or len(cost)==1:
            return 0

        a, b = 0, 0
        for i in range(2, len(cost)+1):
            a, b = b, min(a+cost[i-2], b+cost[i-1])
        
        return b