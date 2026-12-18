from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        n_islands = 0

        coords = [(-1,0), (1,0), (0,-1), (0,1)]

        # BFS
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1":
                    n_islands += 1
                    queue = deque([(i,j)])
                    grid[i][j] = "0"
                    while queue:
                        i0,j0 = queue.popleft()
                        for di,dj in coords:
                            a,b=i0+di,j0+dj
                            if 0<=a<rows and 0<=b<cols and grid[a][b]=="1":
                                grid[a][b] = "0"
                                queue.append((a,b))
        
        # O(r*c) complexity, O(1) space
        return n_islands