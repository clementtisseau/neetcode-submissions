# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if not l1 or not l2:
            return l1 or l2 # this return l1 if l1 not None. Else l2 (even if l2 is None)

        n1, n2 = l1, l2
        dummy = ListNode(0)
        curr = dummy
        r = 0
        while n1 or n2:
            if n1 and n2:
                v = (n1.val+n2.val+r)%10
                r = (n1.val+n2.val+r)//10
                n1 = n1.next
                n2 = n2.next
            
            elif n1:
                v = (n1.val+r)%10
                r = (n1.val+r)//10
                n1 = n1.next
            
            else:
                v = (n2.val+r)%10
                r = (n2.val+r)//10
                n2 = n2.next

            curr.next = ListNode(v)
            curr = curr.next
        
        # here n1 is None and n2 is None. We just add one more node if there is a rest.
        if r>0:
            curr.next = ListNode(r)
            curr = curr.next
        
        return dummy.next