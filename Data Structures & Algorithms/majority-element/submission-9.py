class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        c = 1
        majority = nums[0]
        for i in range(1, len(nums)):
            if nums[i] != majority:
                c -= 1
            else:
                c += 1
            if c == 0:
                majority = nums[i]
                c = 1
        
        return majority