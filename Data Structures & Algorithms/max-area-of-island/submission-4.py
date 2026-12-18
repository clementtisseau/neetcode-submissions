from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rs, cs = len(grid), len(grid[0])

        coords = [(-1,0), (1,0), (0,-1), (0,1)]

        max_aera = 0
        # BFS with queue
        for i in range(rs):
            for j in range(cs):

                if grid[i][j] == 1:
                    aera = 1
                    grid[i][j] = 0
                    queue = deque([(i,j)])
                    while queue:
                        i0,j0 = queue.popleft()
                        for di,dj in coords:
                            a,b = i0+di,j0+dj
                            if 0<=a<rs and 0<=b<cs and grid[a][b]==1:
                                aera += 1
                                grid[a][b] = 0
                                queue.append((a,b))
                
                    max_aera = max(max_aera, aera)
        
        return max_aera
