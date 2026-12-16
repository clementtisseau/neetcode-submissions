from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rs = len(grid)
        cs = len(grid[0])

        to_visit = [(i,j) for i in range(rs) for j in range(cs) if grid[i][j] == 2]

        coords = [(-1,0), (1,0), (0,-1), (0,1)]
        
        time = 0
        while to_visit:
            is_contam = False
            next_visit = []
            for i0,j0 in to_visit:
                for di,dj in coords:
                    if 0<=i0+di<rs and 0<=j0+dj<cs and grid[i0+di][j0+dj] == 1:
                        if not is_contam:
                            time += 1
                            is_contam = True
                        grid[i0+di][j0+dj] = 2
                        next_visit.append((i0+di,j0+dj))
            to_visit = next_visit
        
        any_survivor = any(grid[i][j]==1 for i in range(rs) for j in range(cs))

        return -1 if any_survivor else time