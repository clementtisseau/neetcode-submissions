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
        created = {}

        while curr:
            
            if curr.next:
                # Create the next node, or point to it if it exists
                if curr.next in created:
                    c_curr_next = created[curr.next]
                else:
                    c_curr_next = Node(curr.next.val, None, None)
                    created[curr.next] = c_curr_next
            else:
                c_curr_next = None
            
            
            if curr.random:
                # Create the random node, or point to it if it exists
                if curr.random in created:
                    c_curr_random = created[curr.random]
                else:
                    c_curr_random = Node(curr.random.val, None, None)
                    created[curr.random] = c_curr_random
            else: 
                c_curr_random = None
            

            # Create the current node, or point to it if it exists
            if curr in created:
                c_curr = created[curr]
                c_curr.next = c_curr_next
                c_curr.random = c_curr_random
            else:
                c_curr = Node(curr.val, c_curr_next, c_curr_random)
                created[curr] = c_curr

            curr = curr.next
        
        return created[head]


