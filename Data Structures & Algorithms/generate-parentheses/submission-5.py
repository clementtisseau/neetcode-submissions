class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        path = []

        def backtrack():
            if len(path) == 2*n:
                ans.append("".join(["(" if k else ")" for k in path]))
                return                          # no point in continuing adding parentheses
            
            for i in [0, 1]:
                
                if 2*(sum(path)+i) >= len(path)+1 and sum(path)+i <= n:     
                    # more open than closed parentheses AND at most n open parentheses
                    path.append(i)
                    backtrack()
                    path.pop()

        backtrack()
        return ans 