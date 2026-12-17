class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        j = 0
        k = 0
        for i,n in enumerate(nums):
            if n != val:
                nums[j] = n
                j += 1
            else:
                k += 1

        return len(nums)-k