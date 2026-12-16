class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)

        for i in range(n):
            if nums[i] == val:
                
                j = i
                while j<n and nums[j] == val:
                    j += 1
                
                if j<n:     # j<n      ==>    nums[j] != val
                    nums[i], nums[j] = nums[j], nums[i]
                else:       # j == n   ==>    from i to j everything is val
                    nb_val = n - i
                    return n - nb_val
        
        return n 