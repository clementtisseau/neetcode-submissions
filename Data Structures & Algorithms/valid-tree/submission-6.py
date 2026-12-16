from collections import deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # A valid tree = connected + no cycle.
        # Any 2 of {connected, no cycle, n-1 edges} imply the 3rd:
        # we check n-1 edges, then connectivity.

        if len(edges) != n - 1:
            return False

        graph = {node: [] for node in range(n)}
        for n1, n2 in edges:
            graph[n1].append(n2)
            graph[n2].append(n1)

        # BFS from node 0: the graph is connected iff we reach all n nodes
        queue = deque([0])
        seen = {0}
        while queue:
            node = queue.popleft()
            for neigh in graph[node]:
                if neigh not in seen:
                    seen.add(neigh)
                    queue.append(neigh)

        return len(seen) == n
