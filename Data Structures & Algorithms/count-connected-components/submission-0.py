from collections import deque
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        visited = set()
        n_comp = 0

        graph = {node:[] for node in range(n)}
        for n1, n2 in edges:
            graph[n1].append(n2)
            graph[n2].append(n1)
        

        for node in range(n):
            if node in visited:
                continue
            
            n_comp += 1
            
            queue = deque([node])
            visited.add(node)
            while queue:
                n0 = queue.popleft()
                for neigh in graph[n0]:
                    if neigh not in visited:
                        visited.add(neigh)
                        queue.append(neigh)
        
        return n_comp
