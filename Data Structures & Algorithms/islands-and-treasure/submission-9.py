from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m = len(grid)
        n = len(grid[0])

        coord = [(-1,0), (1,0), (0,-1), (0,1)]
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    queue = deque([(i,j)])
                    while queue:
                        i0, j0 = queue.popleft()
                        dist = grid[i0][j0]     # dist >= 0 and cannot be INF, bc (i0,j0) is in stack
                        for di, dj in coord:
                            if 0<=i0+di<m and 0<=j0+dj<n and grid[i0+di][j0+dj] > dist+1:
                                queue.append((i0+di, j0+dj))
                                grid[i0+di][j0+dj] = dist+1


                            