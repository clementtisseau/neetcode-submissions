from collections import deque
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        # a valid tree is a graph that is : connected, n-1 edges, no-cycle. 
        # 2 of the 3 prop implies the third.
        if n==1:
            return True
        if len(edges) != n-1:
            return False
        
        # Now we need no-cycle or connected

        # --- no-cycle ---
        graph = [[] for _ in range(n)]
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        degrees = {u:len(graph[u]) for u in range(n)}
        # Version of Kahn's algorithm
        clean = set(u for u in degrees if degrees[u]==1)
        queue = deque(u for u in degrees if degrees[u]==1)
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                degrees[v]-=1
                if degrees[v]==1:
                    queue.append(v)
                    clean.add(v)
        
        return len(clean) == n

        
