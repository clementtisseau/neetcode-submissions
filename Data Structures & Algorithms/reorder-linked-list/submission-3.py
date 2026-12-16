# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:


        curr = head
        tail = head
        while tail.next:
            tail = tail.next
        # here tail is the last node

        while curr != tail:
            nxt = curr.next
            curr.next = tail    # the beginning look at the end
            curr = nxt
            tail.next = curr    # the end look at the beginning
            
            prev = curr
            while prev.next != tail:
                prev = prev.next
            prev.next = None
            tail = prev
            