class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_len = 0
        set_nums = set(nums)

        for n in nums:
            if n-1 in set_nums:
                continue    
            length = 1
            curr = n
            while curr+1 in set_nums:
                curr += 1
                length += 1
            max_len = max(max_len, length)
    
        return max_len