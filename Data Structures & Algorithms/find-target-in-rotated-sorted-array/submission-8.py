class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i, k = 0, len(nums)-1
        j = (i+k)//2
        
        while i<=k:
            if nums[i] > nums[k]:       # the "start" is in ]i,k]
                if nums[i] <= nums[j]:   # the "start" is in ]j,k]
                    if target == nums[j]:
                        return j
                    elif target < nums[j] and target >= nums[i]: 
                        k = j-1
                        j = (i+k)//2
                    else:
                        i = j+1
                        j = (i+k)//2
                else:                   # the "start" is in ]i,j]
                    if target == nums[j]:
                        return j
                    elif target > nums[j] and target <= nums[k]: 
                        i = j+1
                        j = (i+k)//2
                    else:
                        k = j-1
                        j = (i+k)//2
            else:   #everything is increasing
                if target == nums[j]:
                    return j
                elif target > nums[j] and target <= nums[k]: 
                    i = j+1
                    j = (i+k)//2
                else:
                    k = j-1
                    j = (i+k)//2
        return -1



            
        
