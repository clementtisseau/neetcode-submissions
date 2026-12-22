class Solution:
    def climbStairs(self, n: int) -> int:
        
        # f = [1]*(n+1)
        # for i in range(2, n+1):
        #     f[i] = f[i-1] + f[i-2]
        
        # return f[-1]

        a, b = 1, 1
        for _ in range(2, n+1):
            a, b = b, a+b
        return b
