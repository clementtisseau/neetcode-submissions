class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen = {}
        for n in nums:
            seen[n] = seen.get(n, 0) + 1
        
        max_f = 0
        max_n = 0
        for n in seen:
            if seen[n] > max_f:
                max_f = seen[n]
                max_n = n

        return max_n 