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
        prev = dummy
        curr = head
        i = 1
        while curr:
            if i < left or i > right:
                i += 1
                prev = curr
                curr = curr.next
            
            else:
                if i == left:       # we remember the first node of the sublist, and the node before it
                    n0 = prev
                    n1 = curr
                    
                elif i == right:    # we link the first node to outside the sublist
                    n0.next = curr
                    n1.next = curr.next                    

                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
                i += 1

        return dummy.next
