class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        for i in range(len(nums)):
            for j in range(min(k, len(nums)-i-1)):
                if nums[i] == nums[i+1+j]:
                    return True

        return False