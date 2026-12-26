class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        hi = lo = best = nums[0]
        for x in nums[1:]:
            candidates = (x, x*hi, x*lo) 
            hi = max(candidates)
            lo = min(candidates)
            best = max(best, hi)
        
        return best