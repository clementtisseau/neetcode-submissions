class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        m, M = 1, max(piles)
        curr_k = (M+m)//2
        final_k = max(piles)

        while m <= M:
            
            h_for_curr_k = sum([n//curr_k + 1 if n%curr_k>0 else n//curr_k for n in piles])
            if h_for_curr_k > h:    # curr k too small to be valid, so m must increase
                m = curr_k + 1
                curr_k = (M+m)//2
            else:                   # curr k valid, let's try a smaller k
                final_k = min(final_k, curr_k)
                M = curr_k - 1
                curr_k = (M+m)//2
        
        return final_k