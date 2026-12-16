class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_nums = set(nums)

        starters = set()
        for n in nums:
            if n-1 not in set_nums:
                starters.add(n) 

        max_len = 0
        for n in starters:
            curr_len = 1
            while n+1 in set_nums:
                n += 1
                curr_len += 1
            max_len = max(max_len, curr_len)
        
        return max_len