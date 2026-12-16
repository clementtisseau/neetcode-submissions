class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        ans = []
        path = []


        def backtrack(start):
            if sum(path) == target:
                ans.append(path[:])
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:  # we don't add in path 
                    continue
                path.append(candidates[i])
                if sum(path) <= target:
                    backtrack(i+1)
                path.pop()

        backtrack(0)
        return ans