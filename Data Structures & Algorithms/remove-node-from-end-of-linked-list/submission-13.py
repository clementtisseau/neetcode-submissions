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
            curr = curr.next
            sz += 1

        c = 0
        dummy = ListNode(0, head)
        curr = dummy
        while c<sz-n:
            curr = curr.next
            c += 1
        
        if curr.next:
            curr.next = curr.next.next
        else:
            curr.next = None

        return dummy.next
