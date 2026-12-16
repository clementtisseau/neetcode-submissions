class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        ans = []
        path = []

        d_d = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
       "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}

        def backtrack(i):
            if len(path) == len(digits):
                ans.append("".join(path))
                return
            for c in d_d[digits[i]]:
                path.append(c)
                backtrack(i+1)
                path.pop()
        
        backtrack(0)
        return ans
