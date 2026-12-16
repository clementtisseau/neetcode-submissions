class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        path = []

        def backtrack(start):
            if sum(path) == target:
                ans.append(path[:])
                return
            for i in range(start, len(nums)):
                path.append(nums[i])
                if sum(path) <= target:
                    backtrack(i)
                path.pop()

        backtrack(0)
        return ans