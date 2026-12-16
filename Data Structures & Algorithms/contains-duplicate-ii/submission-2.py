class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        for j in range(len(nums)):
            for i in range(min(k, len(nums)-j-1)):
                if nums[j] == nums[j+1+i]:
                    return True

        return False