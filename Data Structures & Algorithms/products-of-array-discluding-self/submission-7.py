class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        ans = [1]*len(nums)

        pref = 1
        for i in range(l):
            ans[i] = pref
            pref *= nums[i]

        suf = 1
        for i in range(l-1, -1, -1):
            ans[i] *= suf
            suf *= nums[i]

        return ans
