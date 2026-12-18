# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        if left == right:
            return head


        dummy = ListNode(0, head)

        # we want to attain the node before left
        node_bf_sl = dummy
        for _ in range(left-1):   # if left = 1, we do nothing.
            node_bf_sl = node_bf_sl.next
        
        fst_node_sl = node_bf_sl.next
        
        prev = None
        curr = node_bf_sl.next
        for _ in range(right-left+1): 
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        # Here curr is the first node AFTER the sublist (4)
        # and prev is the last node of the sublist (3)

        node_bf_sl.next = prev
        fst_node_sl.next = curr

        return dummy.next

