# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1
    
        
        opt1 = list1
        opt2 = list2
        
        dummy = ListNode()
        curr = dummy
        while opt1 is not None or opt2 is not None: # opt1 or opt2 is not None        
            if opt1 is None or (opt2 is not None and opt1.val > opt2.val):  # opt1 is None OR 
                curr.next = opt2
                curr = curr.next
                opt2 = opt2.next
            else:
                curr.next = opt1
                curr = curr.next
                opt1 = opt1.next
   

        return dummy.next