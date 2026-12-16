class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate = nums[0]
        counter = 0
        for n in nums:
            if n == candidate:
                counter += 1
            else:
                counter -= 1
            if counter < 1:
                candidate = n
                counter = 1
        return candidate