class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = len(nums)
        i, k = 0, l-1

        while nums[i] > nums[k]:   # it means the min number is in ]nums[i],nums[k]]
            j = (i+k)//2
            if nums[j] > nums[k]:   # it is in ]nums[j],nums[k]]
                i = j+1  
            else:                   # it is in ]nums[i],nums[j]]
                k = j
        
        return nums[i]
        