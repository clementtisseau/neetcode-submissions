class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [[] for _ in range(9)]
        cols = [[] for _ in range(9)]
        cubs = [[] for _ in range(9)]

        for i in range(9):
            for j in range(9):
                if board[i][j] != ".":
                    rows[i].append(board[i][j])
                    cols[j].append(board[i][j])
                    cubs[(i//3)*3 + j//3].append(board[i][j])
        
        for k in range(9):
            if len(set(rows[k])) != len(rows[k]) or len(set(cols[k])) != len(cols[k])  or len(set(cubs[k])) != len(cubs[k]):
                return False
        
        return True

        