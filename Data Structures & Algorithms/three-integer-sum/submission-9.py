class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        l = len(nums)

        for i in range(l-2):
            
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            n = -nums[i]
            j, k = i+1, l-1
            while j<k:
                if nums[j] + nums[k] < n:
                    j += 1
                elif nums[j] + nums[k] > n:
                    k -= 1
                else:
                    result.append([nums[i], nums[j], nums[k]])
                    j += 1

                    while j < k and nums[j] == nums[j - 1]:
                        j += 1

        return result
                
