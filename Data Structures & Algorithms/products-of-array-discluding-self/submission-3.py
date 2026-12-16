class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        prods1 = [1]*l
        prods2 = [1]*l
        prev1 = 1
        prev2 = 1
        for n in range(l):
            prods1[n] = prev1
            prev1 *= nums[n]
        
        for n in range(l):
            prods2[l-1-n] = prev2
            prev2 *= nums[l-1-n]

        ans = []
        for i in range(l):
            ans.append(prods1[i] * prods2[i])

        return ans