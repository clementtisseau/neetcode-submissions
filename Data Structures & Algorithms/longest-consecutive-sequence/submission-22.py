class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)<=1:
            return len(nums)
        
        set_nums = set(nums)
        max_c = 0

        for n in nums:
            if n-1 in set_nums:
                continue
            c = 1
            while n+1 in set_nums:
                n+=1
                c+=1
            max_c = max(max_c, c)

        return max_c 