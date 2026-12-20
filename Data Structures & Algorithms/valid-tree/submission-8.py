from collections import deque
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        # a valid tree is a graph that is : connected, n-1 edges, no-cycle. 
        # 2 of the 3 prop implies the third.

        if len(edges) != n-1:
            return False
        
        # Now we need no-cycle or connected

        # --- connected ---
        graph = [[] for _ in range(n)]
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        # BFS from 0, with queue
        visited = {0}
        queue = deque([0])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if v not in visited:
                    visited.add(v)
                    queue.append(v)

        return len(visited)==n



