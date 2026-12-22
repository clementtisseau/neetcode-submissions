from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        
        # if we rob the house 0, we cannot rob the house n-1
        # if we rob the house n-1, we cannot rob the house 0

        # w/ this function wa can rob house 0, but we cannot rob house n-1
        @cache
        def max_rob_0(i):
            if i == 0:
                return nums[0]
            elif i == 1:
                return max(nums[0], nums[1])
            elif 2 <= i <= n-2:
                return max(max_rob_0(i-1), max_rob_0(i-2)+nums[i])
        
        # w/ this function wa can rob house n-1, but we cannot rob house 0
        @cache
        def max_rob_last(i):
            if i == 0:
                return 0
            elif i == 1:
                return nums[1]
            elif 2 <= i <= n-2:
                return max(max_rob_last(i-1), max_rob_last(i-2)+nums[i])
            elif i == n-1:
                return max(max_rob_last(i-1), max_rob_last(i-2)+nums[i])

        return max(max_rob_0(n-2), max_rob_last(n-1))