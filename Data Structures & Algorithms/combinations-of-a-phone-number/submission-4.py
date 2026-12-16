class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
            
        ans = []
        path = []

        d_d = {2:['a', 'b', 'c'], \
                3:['d', 'e', 'f'], \
                4:['g', 'h', 'i'], \
                5:['j', 'k', 'l'], \
                6:['m', 'n', 'o'], \
                7:['p', 'q', 'r', 's'], \
                8:['t', 'u', 'v'], \
                9:['w', 'x', 'y', 'z']}

        def backtrack(i):
            if len(path) == len(digits):
                ans.append("".join(path))
                return
            for c in d_d[int(digits[i])]:
                path.append(c)
                backtrack(i+1)
                path.pop()
        
        backtrack(0)
        return ans
