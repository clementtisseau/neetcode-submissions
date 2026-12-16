class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        path = []

        def backtrack(start, reste):
            if reste == 0:
                ans.append(path[:])
                return
            for i in range(start, len(nums)):
                path.append(nums[i])
                if nums[i] <= reste:
                    backtrack(i, reste - nums[i])
                path.pop()

        backtrack(0, target)
        return ans