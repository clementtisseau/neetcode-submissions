class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = len(nums)
        i, k = 0, l-1
        j = (i+k)//2

        while i<=k:
            if nums[i] > nums[k]:   # it means the min number is in ]nums[i],nums[k]]
                if nums[j] > nums[k]:   # it is in ]nums[j],nums[k]]
                    i = j+1
                    j = (i+k)//2
                else:                   # it is in ]nums[i],nums[j]]
                    k = j
                    j = (i+k)//2
            else: # it means the mean number is nums[i]
                return nums[i]
        