from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        if len(nums)==0:
            return 0

        @cache 
        def max_rob(i):
            if i == 0:
                return nums[0]
            elif i == 1:
                return max(nums[0], nums[1])
            elif 2 <= i < len(nums) - 1:
                return max(max_rob(i-1), max_rob(i-2)+nums[i])
        
        @cache
        def max_rob_last(i):
            if i == 0:
                return 0
            elif i == 1:
                return nums[1]
            elif 2 <= i < len(nums):
                return max(max_rob_last(i-1), max_rob_last(i-2)+nums[i])
        
        return max(max_rob(len(nums)-2), max_rob_last(len(nums)-1))