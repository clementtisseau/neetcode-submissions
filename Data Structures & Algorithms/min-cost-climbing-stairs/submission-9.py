class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        n = len(cost)   # the number of levels before the top

        # i = 0 means we haven't taken any step yet
        # i = n-1 means there is one last step before the top
        # i = n means we are at the top

        a, b = 0, 0
        for i in range(2, n+1):
            a, b = b, min(cost[i-2]+a, cost[i-1]+b)
        
        return b