class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        path = []

        def backtrack(open_, closed):
            if open_ + closed == 2*n:
                ans.append("".join(path))
                return
            
            if open_+1 >= closed and open_+1 <= n:
                path.append("(")
                backtrack(open_+1, closed)
                path.pop()
            if open_ >= closed+1 and open_ <= n:
                path.append(")")
                backtrack(open_, closed+1)
                path.pop()

        backtrack(0,0)
        return ans
