class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rs, cs = len(grid), len(grid[0])

        max_area = 0

        neighbors = [(-1,0), (1,0), (0,-1), (0,1)]

        def explore(i, j):
            if not (0 <= i < rs and 0 <= j < cs) or grid[i][j] == 0:
                return 0
            grid[i][j] = 0
            area = 1
            for di, dj in neighbors:
                area += explore(i + di, j + dj)
            return area


        for i in range(rs):
            for j in range(cs):
                if grid[i][j] == 1:
                    max_area = max(max_area, explore(i,j))

        return max_area