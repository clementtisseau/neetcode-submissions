class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        path = []

        def backtrack(start, reste):
            if reste == 0:
                ans.append(path[:])
                return      # it means once a path has reached 0, we don't continue it
            for i in range(start, len(nums)):
                n_reste = reste - nums[i]
    
                if n_reste >= 0:
                    path.append(nums[i])
                    backtrack(i, n_reste)
                    path.pop()
        
        backtrack(0, target)
        return ans