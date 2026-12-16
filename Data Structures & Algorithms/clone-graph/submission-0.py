"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        created = {}

        def get_copy(node):
            if node not in created:
                created[node] = Node(node.val)
            return created[node]
        
        to_visit = [node]
        while to_visit:
            next_visit = []
            for n in to_visit:
                copy_n = get_copy(n)
                for m in n.neighbors:
                    if m not in created:
                        next_visit.append(m)
                    copy_m = get_copy(m)
                    copy_n.neighbors.append(copy_m)
            
            to_visit = next_visit
        
        return created[node]
