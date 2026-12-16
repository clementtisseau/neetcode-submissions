class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        f_nums = {}
        for n in nums:
            f_nums[n] = f_nums.get(n, -1) + 1
        return any(v != 0 for v in f_nums.values())