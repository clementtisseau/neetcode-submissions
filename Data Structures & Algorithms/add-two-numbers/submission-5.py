# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        
        dummy = ListNode(0, next = None)
        prev = dummy

        r = 0
        while l1 or l2 or r:
            if l1:
                n1 = l1.val
                l1 = l1.next
            else:
                n1 = 0
            if l2:
                n2 = l2.val
                l2 = l2.next
            else:
                n2 = 0
            
            result = (n1+n2)+r
            r = (result)//10

            curr = ListNode(result%10, next=None)
            prev.next = curr
            prev = curr


        return dummy.next