class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        def mergeSortedArrays(l_nums, r_nums):
            m_nums = []
            i, j = 0, 0
            while i<len(l_nums) or j<len(r_nums):
                if i >= len(l_nums):
                    m_nums.append(r_nums[j])
                    j += 1
                    continue
                elif j >= len(r_nums):
                    m_nums.append(l_nums[i])
                    i += 1
                    continue

                if l_nums[i] < r_nums[j]:
                    m_nums.append(l_nums[i])
                    i += 1
                else:
                    m_nums.append(r_nums[j])
                    j += 1
            return m_nums

        n = len(nums)
        if n <= 1:
            return nums
        else:
            l_nums, r_nums = nums[:n//2], nums[n//2:]
            l_nums, r_nums = self.sortArray(l_nums), self.sortArray(r_nums)
            m_nums = mergeSortedArrays(l_nums, r_nums)
        return m_nums