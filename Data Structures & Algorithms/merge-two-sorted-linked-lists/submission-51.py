# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 or not list2:
            return list1 or list2

        dummy = ListNode(0)
        curr = dummy

        opt1 = list1
        opt2 = list2
        while opt1 or opt2:
            # 1. we find the lower node between the two options
            # 2. we link curr to the lower node
            # 3. we update the lower option, and curr
            
            # 1.
            if not opt1 or (opt2 and opt1.val>opt2.val):   
                curr.next = opt2    # 2.
                curr = opt2         # 3.
                opt2 = opt2.next
            else:                   
                curr.next = opt1    # 2.
                curr = opt1         # 3.
                opt1 = opt1.next
                
        return dummy.next
        


