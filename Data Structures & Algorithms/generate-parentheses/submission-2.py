class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        path = []

        def backtrack():
            if sum(path) == n and len(path) == 2*n:
                res = "".join(["(" if k else ")" for k in path])
                ans.append(res)
                return
            for i in [1, 0]:
                path.append(i)
                if 2*sum(path) >= len(path) and sum(path) <= n and len(path) <= 2*n:   
                    # more open parentheses than closed ones, 
                    # no more than n open parentheses, 
                    # no more than 2*n parentheses (open or closed)
                    backtrack()
                path.pop()

        backtrack()
        return ans