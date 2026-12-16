class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        def mergeSortedArrays(nums1, nums2):
            ans = []
            i = j = 0
            n1, n2 = len(nums1), len(nums2)

            while i<n1 or j<n2:
                if i == n1:
                    ans.append(nums2[j])
                    j += 1
                elif j == n2:
                    ans.append(nums1[i])
                    i += 1
                else: 
                    if nums2[j] < nums1[i]:
                        ans.append(nums2[j])
                        j += 1
                    else:
                        ans.append(nums1[i])
                        i += 1
            return ans
                

        n = len(nums)
        if n <= 1:
            return nums
        return mergeSortedArrays(self.sortArray(nums[:n//2]), self.sortArray(nums[n//2:]))