from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rs = len(board)
        cs = len(board[0])

        coords = [(-1,0), (1,0), (0,-1), (0,1)]

        def convert_non_island(i,j):
            board[i][j] = "F"
            queue = deque([(i,j)])
            while queue:
                i0, j0 = queue.popleft()
                for di,dj in coords:
                    a, b = i0+di, j0+dj
                    if 0<=a<rs and 0<=b<cs and board[a][b] == "O":
                        board[a][b] = "F"
                        queue.append((a,b))

        i = 0
        for j in range(cs):
            if board[i][j] == "O":
                convert_non_island(i,j)
                    
        i = rs-1
        for j in range(cs):
            if board[i][j] == "O":
                convert_non_island(i,j)
        
        j = 0
        for i in range(1,rs-1):
            if board[i][j] == "O":
                convert_non_island(i,j)

        j = cs-1
        for i in range(1,rs-1):
            if board[i][j] == "O":
                convert_non_island(i,j)


        for i in range(rs):
            for j in range(cs):
                if board[i][j] == "O":
                    board[i][j] = "X"
                elif board[i][j] == "F":
                    board[i][j] = "O"

        