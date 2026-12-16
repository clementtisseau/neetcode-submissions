class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # At each step : 
        # [:lo]         0 only
        # [lo:mid]      1 only
        # [mid:hi+1]    ...
        # [hi+1:]       2 only
        lo, mid, hi = 0, 0, len(nums)-1

        while mid <= hi:
            if nums[mid] == 0:      
                nums[lo], nums[mid] = nums[mid], nums[lo]
                lo += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else: # nums[mid] == 2:
                nums[mid], nums[hi] = nums[hi], nums[mid]
                hi -= 1
        return nums
        