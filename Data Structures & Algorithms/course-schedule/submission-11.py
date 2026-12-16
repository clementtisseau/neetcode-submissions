class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # The only question that matters is : is there a cycle in the graph ? 

        graph = {}       # {parent:[children]}
        degrees = {}    # {node: in_degree}
        for p, c in prerequisites:
            graph.setdefault(p, []).append(c)
            
            degrees[p] = degrees.get(p, 0)      # When we encounter the node as a parent,
            degrees[c] = degrees.get(c, 0) + 1  # and when we encounter it as a child.

        # ans = []
        stack = [n for n in degrees if degrees[n]==0]
        while stack:
            n = stack.pop()
            # ans.append(n)
            for c in graph.get(n, []):  # if n is not a parent
                degrees[c] -= 1
                if degrees[c] == 0:
                    stack.append(c)
                    

        # return ans[::-1]

        return all(d==0 for d in degrees.values())