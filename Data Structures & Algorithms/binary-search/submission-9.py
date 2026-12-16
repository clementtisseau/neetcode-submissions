class Solution:
    def search(self, nums: List[int], target: int) -> int:
        m, M = 0, len(nums)-1
        idx = (M+m)//2
        ans = nums[idx]
        while ans != target and m<M:
            if M == m+1:
                idx = M
                ans = nums[idx]
                break
            if ans < target:
                m = (M+m)//2
                idx = (M+m)//2
            else:
                M = (M+m)//2
                idx = (M+m)//2
            ans = nums[idx]
            
        if ans == target:
            return idx
        else:
            return -1