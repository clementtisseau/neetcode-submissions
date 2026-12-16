from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rs = len(grid)
        cs = len(grid[0])

        # to_visit = [(i,j) for i in range(rs) for j in range(cs) if grid[i][j] == 2]
        to_visit = []
        fresh = 0
        for i in range(rs):
            for j in range(cs):
                if grid[i][j]==2:
                    to_visit.append((i,j))
                if grid[i][j]==1:
                    fresh += 1

        coords = [(-1,0), (1,0), (0,-1), (0,1)]
        
        time = 0
        while to_visit:
            next_visit = []
            for i0,j0 in to_visit:
                for di,dj in coords:
                    a, b = i0+di, j0+dj
                    if 0<=a<rs and 0<=b<cs and grid[a][b] == 1:
                        fresh -= 1
                        grid[a][b] = 2
                        next_visit.append((a,b))
            if next_visit:
                time += 1
            to_visit = next_visit
        
        # any_survivor = any(grid[i][j]==1 for i in range(rs) for j in range(cs))
        # better to count the fresh oranges

        return time if fresh == 0 else -1