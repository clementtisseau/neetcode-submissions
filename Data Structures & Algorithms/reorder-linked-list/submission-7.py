# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
            
        # now slow is the middle. 
        snd_head = slow.next
        slow.next = None

        # we invert the second list:
        prev = None
        curr = snd_head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        # prev is the new beginning of this second list

        # merge two lists
        curr = head
        nxt = prev
        while curr:
            nxt_curr = curr.next
            curr.next = nxt
            curr = nxt
            nxt = nxt_curr
        


