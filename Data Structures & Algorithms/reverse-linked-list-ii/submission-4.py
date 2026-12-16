# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        dummy = ListNode(0, head)

        prev_node = dummy
        for _ in range(left-1):
            prev_node = prev_node.next

        # prev_node is the node before the list to reverse
        
        prev = None
        node = prev_node.next   # the first node of the list to reverse
        curr = node
        for _ in range(right-left+1):     # while curr is useless, it is supposed to always be true
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        prev_node.next = prev       
        node.next = curr      

        return dummy.next     


