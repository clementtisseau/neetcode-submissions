class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        # nums[0] >= 1 by def
        slow = 0
        fast = 0

        # Phase 1
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        # Phase 2
        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        
        return slow