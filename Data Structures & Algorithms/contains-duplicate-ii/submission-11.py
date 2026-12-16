class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if len(nums)<=k+1:
            return len(set(nums))!=len(nums)

        win = set([nums[j] for j in range(k+1)])      # {0th, 1th, ..., kth} : k+1 elements
        if len(win)<k+1:
                return True

        for i in range(len(nums)-k-1):              # i in [0, 1, ..., n-k-1]. 
        # At i=n-k-2, we remove element i=n-k-2 and append i+k+1=n-1.
            win.remove(nums[i])
            win.add(nums[i+k+1])
            if len(win)<k+1:
                return True
            
        return False