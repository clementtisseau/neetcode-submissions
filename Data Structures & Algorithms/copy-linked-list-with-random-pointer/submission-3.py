"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        
        curr = head
        dummy = Node(0, next = curr, random = None)
        copy = Node(head.val, next = None, random = None)
        dummy_copy = Node(0, next = copy, random = None)


        created_nodes = {curr:copy}
        
        # Create everything
        while curr:
            if curr.next:
                if curr.next in created_nodes:        # the next node already exist
                    nxt_copy = created_nodes[curr.next]
                else:
                    nxt_copy = Node(curr.next.val, next = None)
                    created_nodes[curr.next] = nxt_copy
            else:
                nxt_copy = None
            copy.next = nxt_copy

            if curr.random:
                if curr.random in created_nodes:        # the random node already exist
                    rdm_copy = created_nodes[curr.random]
                else: 
                    rdm_copy = Node(curr.random.val, next = None)
                    created_nodes[curr.random] = rdm_copy
            else:
                rdm_copy = None
            copy.random = rdm_copy

            copy = nxt_copy
            curr = curr.next

        return dummy_copy.next

        
        

