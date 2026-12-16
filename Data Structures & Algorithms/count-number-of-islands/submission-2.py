class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()

        rs, cs = len(grid), len(grid[0])

        n_island = 0

        neighbors = [(-1, 0), (1,0), (0,-1), (0,1)]

        def explore(i,j):
            for n in neighbors:
                if 0<=i+n[0]<rs and 0<=j+n[1]<cs and grid[i+n[0]][j+n[1]]=="1" and (i+n[0], j+n[1]) not in visited:
                    visited.add((i+n[0], j+n[1]))
                    explore(i+n[0], j+n[1])

        for i in range(rs):
            for j in range(cs):
                if grid[i][j] == "1" and (i,j) not in visited:
                    n_island += 1
                    visited.add((i,j))
                    explore(i,j)

        return n_island



                