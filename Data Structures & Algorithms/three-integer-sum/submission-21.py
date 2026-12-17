class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()

        ans = []

        for i in range(n-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            
            j = i+1
            k = n-1
            while j<k:
                target = nums[i]+nums[j]+nums[k]
                if target == 0:
                    ans.append([nums[i],nums[j],nums[k]])
                    
                    # deal with duplicates
                    # we only increase j, because k will decrease alone
                    j += 1
                    while j<n and nums[j] == nums[j-1]:
                        j += 1

                elif target > 0:
                    # we don't have to deal with duplicates here
                    # if nums[k-1]==nums[k], we still have target > 0
                    k -= 1  
                else: # target < 0:
                    j += 1

        return ans




        # deal with duplicate at the end