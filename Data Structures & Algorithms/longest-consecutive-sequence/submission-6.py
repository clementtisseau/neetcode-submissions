class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        visited_set = set()
        max_cons_len = 0

        for n in nums_set:
            if n in visited_set:
                continue
            visited_set.add(n)
            inf, sup = n, n
            cons_len = 1
            while sup+1 in nums_set:
                sup += 1
                visited_set.add(sup)
                cons_len += 1
            while inf-1 in nums_set:
                inf -= 1
                visited_set.add(inf)
                cons_len += 1
            if max_cons_len < cons_len:
                max_cons_len = cons_len

        return max_cons_len
                