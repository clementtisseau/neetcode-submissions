class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # solution sans backtracking
        
        if not digits:
            return []
        
        ans = [""]

        d_d = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
       "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}

        for d in digits:
            ans = [p + c for p in ans for c in d_d[d]]
        
        return ans