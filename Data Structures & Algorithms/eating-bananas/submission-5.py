class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if h == len(piles):
            k = max(piles)
            return k

        if h >= sum(piles):
            return 1
        # we have h >= len(piles). h is fixed
        # for h = len(piles) hours, we need k = max(piles)
        # but we might have h > len(piles), so we could have k < max(piles)
        # so 0 < k < max(piles)


        # (k + piles[i] - 1)//k = 1 + (piles[i]-1)//k : the number of hours to eat the ith position at k per h
        lo, hi = 1, max(piles)-1
        min_k = max(piles)
        while lo<=hi:
            k = (lo+hi)//2
            h_for_k = sum((1 + (p-1)//k) for p in piles)
            if h_for_k <= h:    
                # we eat everything in less than h hours, so k is valid
                # and we can try to decrease k
                hi = k-1
                min_k = k
            else:               # we take too many hours, so k must increase
                lo = k+1

        return min_k
                




