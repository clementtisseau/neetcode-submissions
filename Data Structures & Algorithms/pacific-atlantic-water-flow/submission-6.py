class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rs, cs = len(heights), len(heights[0])

        ans = []

        coords = [(-1,0), (1,0), (0,-1), (0,1)]
        
        def explore(i,j):
            is_pacific = False
            is_atlantic = False
            
            to_visit = [(i,j)]
            visited = {(i,j)}
            while to_visit:
                next_visit = []
                for i0,j0 in to_visit:
                    if i0==0 or j0==0:
                        is_pacific = True
                        
                    if i0==rs-1 or j0==cs-1:
                        is_atlantic = True

                    if is_pacific and is_atlantic:
                        return True
                        
                    for di,dj in coords:
                        a, b = i0+di, j0+dj
                        if 0<=a<rs and 0<=b<cs and heights[a][b] <= heights[i0][j0] and (a,b) not in visited:
                            visited.add((a,b))
                            next_visit.append((a,b))
                
                to_visit = next_visit
            
            return False
        
        # We build a list of candidates, cells that do not flow, cells that flow
        candidates = []
        do_flow = set()
        do_not_flow = set()
        for i in range(rs):
            for j in range(cs):
                curr_height = heights[i][j]
                if (i == rs-1 and j == 0) or (i == 0 and j == cs-1):
                    do_flow.add((i,j))
                    ans.append([i,j])
                elif any(0<=i+di<rs and 0<=j+dj<cs and heights[i+di][j+dj] <= curr_height for di,dj in coords):
                    candidates.append((i,j))
                else:
                    do_not_flow.add((i,j))


        # We explore each candidate
        for i,j in candidates:
            # if the cell doesn't flow, we know its lower neighbors do not either
            if (i,j) in do_not_flow:
                for di,dj in coords:
                    a, b = i+di, j+dj
                    if 0<=a<rs and 0<=b<cs and heights[a][b] <= heights[i][j] and (a,b) not in do_not_flow:
                        do_not_flow.add((a,b))

            # if the cell flows, we know its higher neighbors do also
            elif (i,j) in do_flow:
                for di,dj in coords:
                    a, b = i+di, j+dj
                    if 0<=a<rs and 0<=b<cs and heights[a][b] >= heights[i][j] and (a,b) not in do_flow:
                        do_flow.add((a,b))
                        ans.append([a,b])
            
            # if we don't know yet 
            else:
                # we explore to determine if it flows or not
                is_flowing = explore(i,j)
                
                # and update the neighbors accordignly
                if is_flowing:
                    do_flow.add((i,j))
                    ans.append([i,j])
                    for di,dj in coords:
                        a, b = i+di, j+dj
                        if 0<=a<rs and 0<=b<cs and heights[a][b] >= heights[i][j] and (a,b) not in do_flow:
                            do_flow.add((a,b))
                            ans.append([a,b])
                else: 
                    do_not_flow.add((i,j))
                    for di,dj in coords:
                        a, b = i+di, j+dj
                        if 0<=a<rs and 0<=b<cs and heights[a][b] <= heights[i][j] and (a,b) not in do_not_flow:
                            do_not_flow.add((a,b))

        
        return ans
            

                            
