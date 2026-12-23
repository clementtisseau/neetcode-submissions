class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if len(cost)==0 or len(cost)==1:
            return 0

        a, b = 0, 0     # a is the min cost at index 0, b at index 1
        for i in range(2, len(cost)+1):
            # a is the min cost at index i-2, b at index i-1
            a, b = b, min(a+cost[i-2], b+cost[i-1])
            # a is the min cost at index i-1, b at index i
        
        return b