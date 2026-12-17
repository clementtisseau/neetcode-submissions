from collections import deque
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        # better data-structure for the graph imo
        graph = {}      # {node:[neighbors]}
        for n1, n2 in edges:
            graph.setdefault(n1, []).append(n2)
            graph.setdefault(n2, []).append(n1)
        
        degrees = {n:len(graph[n]) for n in graph}
        non_loop_edges = set()

        queue = deque(n for n in degrees if degrees[n]==1)
        visited = set()
        while queue:
            n = queue.popleft()
            visited.add(n)
            for neigh in graph[n]:
                non_loop_edges.add((n,neigh))
                non_loop_edges.add((neigh,n))
                degrees[neigh] -= 1
                if degrees[neigh] == 1:
                    queue.append(neigh)
        
        # Now in degrees, all the nodes with degree > 1 are part of the non_loop_edges
        last_edge = None
        for e in edges: # [n1,n2]
            n1,n2 = e
            if (n1,n2) in non_loop_edges:
                continue
            last_edge = e

        return last_edge
        


        
        
        


