"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if not node:
            return None

        queue = deque([node])
        seen = {node:Node(node.val)}
        while queue:
            n = queue.popleft()
            n_copy = seen[n]
            for neigh in n.neighbors:   # we always have at least []
                if neigh not in seen:
                    queue.append(neigh)
                    neigh_copy = Node(neigh.val)
                    seen[neigh] = neigh_copy
                else:
                    neigh_copy = seen[neigh]
                
                n_copy.neighbors.append(neigh_copy)

        return seen[node]