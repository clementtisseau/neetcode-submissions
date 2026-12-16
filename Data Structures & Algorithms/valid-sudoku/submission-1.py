class Solution:
    def isValidSudoku(self, board):
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        squares = [set() for _ in range(9)]
        for i in range(9):
            for j in range(9):
                v = board[i][j]
                if v == ".":
                    continue
                s = (i // 3) * 3 + j // 3
                if v in rows[i] or v in cols[j] or v in squares[s]:
                    return False
                rows[i].add(v)
                cols[j].add(v)
                squares[s].add(v)
        return True