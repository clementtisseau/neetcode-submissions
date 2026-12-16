class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        

        for j in range(len(nums)):
            for i in range(k):
                if j+1+i<len(nums) and nums[j] == nums[j+1+i]:
                    return True

        return False