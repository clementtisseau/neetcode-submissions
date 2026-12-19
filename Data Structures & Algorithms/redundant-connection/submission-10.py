from collections import deque
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        # Every node has a neighbor, since connected
        graph = {}
        for u,v in edges:
            graph.setdefault(u, []).append(v)
            graph.setdefault(v, []).append(u)
        # The degree of each node. >= 1
        degrees = {u:len(graph[u]) for u in graph}

        # Let's have all the node of degree one
        queue = deque([u for u in degrees if degrees[u]==1])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                degrees[v] -= 1
                if degrees[v] == 1:
                    queue.append(v)
        # after this loop, all vertices with deg > 1 are part of a cycle

        for u,v in reversed(edges):
            if degrees[u]>1 and degrees[v]>1:
                return [u,v]