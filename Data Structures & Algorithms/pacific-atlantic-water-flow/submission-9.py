from collections import deque
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rs, cs = len(heights), len(heights[0])

        coords = [(-1,0), (1,0), (0,-1), (0,1)]
        

        # Pacific
        to_visit_list = [(0,j) for j in range(cs)] + [(i,0) for i in range(1,rs)]
        to_visit = deque(to_visit_list)
        pacific_cells = set(to_visit_list)
        while to_visit:
            i,j = to_visit.popleft()
            for di,dj in coords:
                a, b = i+di, j+dj
                if 0<=a<rs and 0<=b<cs and heights[a][b] >= heights[i][j] and (a,b) not in pacific_cells:
                    to_visit.append((a,b))
                    pacific_cells.add((a,b))

        # Atlantic
        to_visit_list = [(rs-1,j) for j in range(cs)] + [(i,cs-1) for i in range(rs-1)]
        to_visit = deque(to_visit_list)
        atlantic_cells = set(to_visit_list)
        while to_visit:
            i,j = to_visit.popleft()
            for di,dj in coords:
                a, b = i+di, j+dj
                if 0<=a<rs and 0<=b<cs and heights[a][b] >= heights[i][j] and (a,b) not in atlantic_cells:
                    to_visit.append((a,b))
                    atlantic_cells.add((a,b))

        # Intersection of two sets
        ans = []
        for i in range(rs):
            for j in range(cs):
                if (i,j) in pacific_cells and (i,j) in atlantic_cells:
                    ans.append([i,j])

        return ans