class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        lo, hi = 0, n-1
        

        while lo <= hi:             # < or <= ???
            mid = (lo+hi)//2        # 
            if nums[mid] == target:
                return mid

            if nums[mid] >= nums[lo]:               # the left part is sorted
                if nums[lo] <= target < nums[mid]:  # target is in the sorted part
                    hi = mid-1
                else:                               
                    lo = mid+1
            else:                                   # the right part is sorted
                if nums[mid] < target <= nums[hi]:  # target is in the sorted part
                    lo = mid+1
                else:                               
                    hi = mid-1
            
        return -1
