class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        lo, hi = 0, len(nums)-1

        while lo<=hi:
            mid = (lo+hi)//2

            if nums[lo]<=nums[hi]: 
                return nums[lo]

            else:   # nums[lo]>nums[hi]
                if nums[mid]>=nums[lo]:
                    lo = mid+1
                else:   # nums[mid]<=nums[hi] : nums[lo]>nums[mid]>nums[hi] impossible
                    hi = mid
