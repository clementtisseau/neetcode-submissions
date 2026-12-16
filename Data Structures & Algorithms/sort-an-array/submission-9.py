class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # merge sort algo (recursive algo)

        def mergeSortedArrays(nums1: List[int], nums2: List[int]):
            n1, n2 = len(nums1), len(nums2)
            i, j = 0, 0

            ans = []

            while i<n1 or j<n2:
                if i == n1:
                    ans.append(nums2[j])
                    j += 1
                    continue
                elif j == n2:
                    ans.append(nums1[i])
                    i += 1
                    continue
                if nums1[i] <= nums2[j]:
                    ans.append(nums1[i])
                    i += 1
                else:
                    ans.append(nums2[j])
                    j += 1
            
            return ans

        n = len(nums)
        if n > 1:
            a = self.sortArray(nums[:n//2])
            b = self.sortArray(nums[n//2:])
            return mergeSortedArrays(a,b)
        else:
            return nums
