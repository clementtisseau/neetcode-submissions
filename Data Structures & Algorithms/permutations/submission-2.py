class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        path = []
        used = set()
        n = len(nums)

        def backtrack():
            if len(path) == n:
                ans.append(path[:])
            for i in range(0, n):
                if i in used:
                    continue
                path.append(nums[i])
                used.add(i)
                backtrack()
                path.pop()
                used.remove(i)
        
        
        backtrack()
        return ans