from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        degrees = [0]*numCourses

        for l in prerequisites:
            p,c = l[0],l[1]
            graph[p].append(c)
            degrees[c] += 1
        
        ans = []
        queue = deque(n for n in range(numCourses) if degrees[n]==0)
        while queue:
            n = queue.popleft()
            ans.append(n)
            for c in graph[n]:
                degrees[c] -= 1
                if degrees[c] == 0:
                    queue.append(c)
        
        return ans[::-1] if len(ans)==numCourses else []