class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()

        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:  # if duplicate
                continue
            
            j = i+1
            k = len(nums)-1
            while j<k:

                if nums[j]+nums[k]+nums[i] == 0:
                    ans.append([nums[i],nums[j],nums[k]])

                    j += 1  # j<k => j+1<=k
                    while nums[j]==nums[j-1] and j<k:   # while duplicate
                        j += 1

                elif nums[j]+nums[k]+nums[i] < 0:
                    j += 1
                else:
                    k -= 1

        return ans
