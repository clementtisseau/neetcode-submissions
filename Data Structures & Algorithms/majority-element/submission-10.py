class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        maj_el = nums[0]
        count = 0
        for i in range(len(nums)):
            if nums[i] == maj_el:
                count += 1
            else:
                count -= 1
                if count == 0:
                    maj_el = nums[i]
                    count = 1
        
        return maj_el
