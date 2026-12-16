# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find the middle

        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        head1 = head.next
        head2 = slow.next
        slow.next = None

        # Reverse 2nd list
        prev = None
        curr = head2

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        head2 = prev

        # Merge both lists
    
        curr = head
        nxt = head2
        
        while curr:
            nxt_nxt = curr.next
            curr.next = nxt
            curr = nxt
            nxt = nxt_nxt
        