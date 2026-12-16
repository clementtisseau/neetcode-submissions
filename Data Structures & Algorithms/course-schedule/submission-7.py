class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # The only question that matters is : is there a cycle in the graph ? 

        graph = {}       # {parents:[children]}
        degrees = {}    # {node: in_degree}
        for i in range(len(prerequisites)):
            graph.setdefault(prerequisites[i][0], []).append(prerequisites[i][1])

            # When we encounter the node as a parent:
            degrees[prerequisites[i][0]] = degrees.get(prerequisites[i][0], 0)
            # but when we encounter it as a child
            degrees[prerequisites[i][1]] = degrees.get(prerequisites[i][1], 0) + 1


        to_visit = [n for n in degrees if degrees[n]==0]
        while to_visit:
            next_visit = []
            for n in to_visit:
                if n not in graph:
                    continue
                for c in graph[n]:
                    degrees[c] -= 1
                    if degrees[c] == 0:
                        next_visit.append(c)
            to_visit = next_visit

        return all(d==0 for d in degrees.values())