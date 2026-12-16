class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)-1

        # We must make sure that the result is ALWAYS between lo and hi
        while lo<=hi:   
            mid = (lo+hi)//2
            if nums[mid] == target:
                return mid
            
            if nums[mid] >= nums[lo]:        # the left part is sorted (and potentially the right part also)
                if nums[mid] > target >= nums[lo]:
                    hi = mid-1
                else:
                    lo = mid+1
            else:                           # the right part is sorted (and not the left part)
                if nums[hi] >= target > nums[mid]:
                    lo = mid+1
                else:
                    hi = mid-1
        
        return -1

            