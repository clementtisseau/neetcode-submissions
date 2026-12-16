class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        
        win = set()
        for i,x in enumerate(nums):
            if i>k:
                win.remove(nums[i-(k+1)])
            if x in win:
                return True
            win.add(x)
        
        return False