from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        #Kahn's algorithm

        graph = {}      # {parent:[children]}
        degrees = {}    # {node:in_deg}
        for l in prerequisites:
            p,c = l[0],l[1]
            graph.setdefault(p, []).append(c)

            degrees[p] = degrees.get(p, 0)          # when the node is a parent: we don't add a degree
            degrees[c] = degrees.get(c, 0) + 1      # when the node is a child: we add a degree
        
        for n in range(numCourses):
            if n not in degrees:
                degrees[n] = 0
                graph[n] = []

        queue = deque(n for n in degrees if degrees[n]==0)
        ans = []
        while queue:
            n = queue.popleft()
            ans.append(n)
            for c in graph.get(n, []):
                degrees[c] -= 1
                if degrees[c] == 0:
                    queue.append(c)
        
        return ans[::-1] if len(ans)==len(degrees) else []