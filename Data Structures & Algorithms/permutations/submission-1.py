class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        path = []
        n = len(nums)

        def backtrack(starts):
            if len(path) == n:
                ans.append(path[:])
            for i in range(0, n):
                if i in starts:
                    continue
                path.append(nums[i])
                starts.add(i)
                backtrack(starts)
                path.pop()
                starts.remove(i)
        
        s = set()
        backtrack(s)
        return ans