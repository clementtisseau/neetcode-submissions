from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rs, cs = len(board), len(board[0])

        coords = [(-1,0), (1,0), (0,-1), (0,1)]

        # We build a queue of all non-islands
        queue = deque()
        for i in range(rs):
            for j in range(cs):
                if ((i==0) or (i==rs-1) or (j==0) or (j==cs-1)) and board[i][j]=="O":
                    queue.append((i,j))
                    board[i][j] = "F"
        
        while queue:
            i0,j0 = queue.popleft()
            for di,dj in coords:
                a, b = i0+di, j0+dj
                if 0<=a<rs and 0<=b<cs and board[a][b] == "O":
                    board[a][b] = "F"
                    queue.append((a,b))

        for i in range(rs):
            for j in range(cs):
                if board[i][j] == "O":
                    board[i][j] = "X"
                if board[i][j] == "F":
                    board[i][j] = "O"


        
