class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        c0, c1, c2 = 0, 0, 0
        for n in nums:
            if n == 0:
                c0 += 1
            elif n == 1:
                c1 +=1
            else:
                c2 += 1
        for i in range(len(nums)):
            if i < c0:
                nums[i] = 0
            elif c0 <= i < c0 + c1:
                nums[i] = 1
            else:
                nums[i] = 2
                    
