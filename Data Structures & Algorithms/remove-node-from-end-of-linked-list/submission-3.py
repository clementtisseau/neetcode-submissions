# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        sz = 0
        curr = head
        while curr:
            sz += 1
            curr = curr.next
        
        idx_node = sz - (n-1)     # 1 being the first node. 1 <= idx_node <= sz
        # we need to do idx_node-1 jumps (from head) to attain the node we want to remove
        # we need to do idx_node-2 jumps

        if idx_node == 1:   # we want to remove the first element of the list
            nxt = head.next
            head.next = None
            head = nxt
            return head
        else:               # we want to remove an element after
            i = 0
            b_node = head
            while i < idx_node-2:   # we stop just before the node to remove...
                b_node = b_node.next
                i += 1

        a_node = b_node.next.next   # ... and we remove it
        b_node.next = a_node

        return head
