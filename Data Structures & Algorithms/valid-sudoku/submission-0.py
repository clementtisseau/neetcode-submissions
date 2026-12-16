class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows_valid = True
        cols_valid = True
        squares_valid = True
        rows = {i:[] for i in range(9)}
        cols = {i:[] for i in range(9)}
        squares = {i:[] for i in range(9)}
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                rows[i].append(board[i][j])
                cols[j].append(board[i][j])
                squares[(i//3)*3 + (j//3)].append(board[i][j])

        for k in range(9):
            rows_valid *= len(rows[k]) == len(set(rows[k]))
            cols_valid *= len(cols[k]) == len(set(cols[k]))
            squares_valid *= len(squares[k]) == len(set(squares[k]))
        
        return bool(rows_valid * cols_valid * squares_valid)