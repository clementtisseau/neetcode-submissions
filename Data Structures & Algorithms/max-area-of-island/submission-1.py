class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rs, cs = len(grid), len(grid[0])

        max_area = 0
        curr_area = 0
        visited = set()

        neighbors = [(-1,0), (1,0), (0,-1), (0,1)]

        def explore(i,j):
            nonlocal curr_area
            for n in neighbors:
                if 0<=i+n[0]<rs and 0<=j+n[1]<cs and grid[i+n[0]][j+n[1]] == 1 and (i+n[0],j+n[1]) not in visited:
                    visited.add((i+n[0],j+n[1]))
                    curr_area += 1
                    explore(i+n[0],j+n[1])


        for i in range(rs):
            for j in range(cs):
                if grid[i][j] == 1 and (i,j) not in visited:
                    visited.add((i,j))
                    curr_area = 1
                    explore(i,j)
                    max_area = max(max_area, curr_area)

        return max_area