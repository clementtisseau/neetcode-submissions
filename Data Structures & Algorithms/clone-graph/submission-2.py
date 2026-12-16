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
        
        stack = [node]
        get_copy(node)
        while stack:
            n = stack.pop()
            for m in n.neighbors:
                if m not in created:
                    stack.append(m)
                copy_m = get_copy(m)
                created[n].neighbors.append(copy_m)
        
        return created[node]