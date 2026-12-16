class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        path = []
        seen = set()
        n = len(nums)

        def backtrack():
            if len(path) == n:
                ans.append(path[:])
            for i in range(n):
                if nums[i] not in seen:
                    path.append(nums[i])
                    seen.add(nums[i])
                    backtrack()
                    path.pop()
                    seen.remove(nums[i])

        backtrack()
        return ans