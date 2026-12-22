from functools import cache
class Solution:
    def climbStairs(self, n: int) -> int:

        # Here is the idea id 1D DP:
        # We want to know how many ways to go from step 0 to step n.  

        @cache
        def ways(i):        # ways(i): number of ways to go from step i to step n
            if i == n:
                return 1
            if i > n:
                return 0
            else:
                return ways(i+1) + ways(i+2)
            
        return ways(0)