class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums)-1

        while lo<=hi:
            mid = (lo+hi)//2
            if nums[lo]<nums[hi]:   # the array is not rotated
                return nums[lo]
            else:                   # (nums[lo]>nums[hi]) the array is rotated 
                if nums[mid]<nums[hi]:  # min is in [lo+1, mid]
                    lo += 1
                    hi = mid
                else:               # (nums[mid]>nums[lo]) min is in [mid+1, hi] 
                    lo = mid+1
        
        return nums[mid]

