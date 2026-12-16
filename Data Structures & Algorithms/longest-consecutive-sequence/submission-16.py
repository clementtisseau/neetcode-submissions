class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        cons_max = 0
        snums = set(nums)

        bnums = set()
        for n in nums:
            if n-1 in snums:    # it is not a beginning
                continue
            else:
                bnums.add(n)

        for n in bnums:
            curr = n
            curr_max = 1
            while curr+1 in snums:
                curr += 1
                curr_max += 1
            cons_max = max(cons_max, curr_max)
        return cons_max
