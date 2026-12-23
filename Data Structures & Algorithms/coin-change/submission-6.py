class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        d_p = [0]+[float('inf')]*(amount)

        for i in range(1,amount+1):  # we want to count the min coins to compute i
            for c in coins:
                if i-c<0:   # actually impossible to reach i using this coin c
                    continue
                else:       # we can reach i by being in i-c and adding c
                    # so the min coins to be in i-c+1
                    d_p[i] = min(d_p[i], d_p[i-c]+1)    

        return d_p[-1] if d_p[-1]<float('inf') else -1