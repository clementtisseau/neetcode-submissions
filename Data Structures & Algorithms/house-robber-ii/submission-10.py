from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        if len(nums)==0:
            return 0

        a, b = nums[0], max(nums[0], nums[1])
        for i in range(2, len(nums)-1):
            a, b = b, max(b, a+nums[i])
        
        c, d = 0, nums[1]
        for i in range(2, len(nums)):
            c, d = d, max(d, c+nums[i])
        
        return max(b,d)