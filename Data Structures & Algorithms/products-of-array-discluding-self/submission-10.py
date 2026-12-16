class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        l1 = [1]*l
        l2 = [1]*l
        prod1, prod2 = 1, 1
        for i in range(l):
            l1[i] = prod1
            l2[l-1-i] = prod2
            prod1 *= nums[i]
            prod2 *= nums[l-1-i]
        
        return [n*m for n,m in zip(l1, l2)]
        
