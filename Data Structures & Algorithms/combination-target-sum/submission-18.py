class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        ans = []
        path = []

        def backtrack(start):
            if sum(path)==target:
                ans.append(path[:])
            
            for i in range(start, len(nums)):
                if sum(path)+nums[i] <= target:
                    path.append(nums[i])
                    backtrack(i)
                    path.pop()
        
        backtrack(0)
        return ans