from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        @cache
        def max_rob(i):
            if i == 0:
                return nums[0]
            elif i == 1:
                return max(nums[0], nums[1])
            elif 2 <= i <= n-1:
                return max(max_rob(i-1), max_rob(i-2) + nums[i])
        
        return max_rob(n-1)
