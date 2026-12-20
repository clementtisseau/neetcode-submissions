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

        copied = {} # {node: copy_node}

        def get_copy(n):
            if n not in copied:
                copied[n] = Node(n.val)                
            return copied[n]

        visited = {node}
        queue = deque([node])
        while queue:
            n = queue.popleft()
            copy_n = get_copy(n)
            for neigh in n.neighbors:
                if neigh not in visited:
                    visited.add(neigh)
                    queue.append(neigh)
                copy_n.neighbors.append(get_copy(neigh))     # for each node n, we add all its neighbors 
        
        return get_copy(node)