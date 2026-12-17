class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        if len(nums) == 2:
            return nums[0]
        # We have n+1 elements, all contained between 1 and n. One must appear two times

        slow = nums[0]
        fast = nums[nums[0]]
        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]
            

        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
