class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # The only question that matters is : is there a cycle in the graph ? 

        graph = {}       # {parent:[children]}
        degrees = {}    # {node: in_degree}
        for p, c in prerequisites:
            graph.setdefault(p, []).append(c)
            # When we encounter the node as a parent:
            degrees[p] = degrees.get(p, 0)
            # but when we encounter it as a child
            degrees[c] = degrees.get(c, 0) + 1


        stack = [n for n in degrees if degrees[n]==0]
        while stack:
            n = stack.pop()
            for c in graph.get(n, []):  # if n is not a parent
                degrees[c] -= 1
                if degrees[c] == 0:
                    stack.append(c)
            
        return all(d==0 for d in degrees.values())