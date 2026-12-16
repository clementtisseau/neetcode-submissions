from collections import deque
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        # Property: a valid tree with n nodes has exactly n-1 edges.
        # (less edges implies a forest, i.e. several seperated trees)

        # Def of a valid tree:
        # we need to check 2 things among the following 3: (any 2 implies the 3rd one)
        # - connex
        # - co cycle
        # - n-1 edges


        if n==1:
            return True

        # is it connex?
        graph = {node:[] for node in range(n)}
        for e in edges:
            n1, n2 = e[0], e[1]
            graph[n1].append(n2)
            graph[n2].append(n1)

        queue = deque([edges[0][0]])        # we take any node, and we explore the graph from it
        seen = set()
        while queue:
            node = queue.popleft()
            for neigh in graph[node]:
                if neigh not in seen:
                    seen.add(neigh)
                    queue.append(neigh)
        
        # n-1 edges?
        n_edges = len(edges)
        
        return n_edges == n-1 and len(seen) == n
