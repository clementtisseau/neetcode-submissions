class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        path = []
        candidates.sort()

        def backtrack(start, reste):
            if reste == 0:
                ans.append(path[:])
            
            for i in range(start, len(candidates)):
                if reste - candidates[i] >= 0:
                    if i > start and candidates[i] == candidates[i-1]:
                        continue
                    path.append(candidates[i])
                    backtrack(i+1, reste-candidates[i])
                    path.pop()
        
        backtrack(0, target)
        return ans