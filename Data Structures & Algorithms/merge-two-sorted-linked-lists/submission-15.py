# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        
        dummy = ListNode()

        while list1 is not None or list2 is not None:
            if list1 is None:
                nxt = list2.next
                list2.next = dummy
                dummy = list2
                list2 = nxt
            elif list2 is None:
                nxt = list1.next
                list1.next = dummy
                dummy = list1
                list1 = nxt
            
            elif list1.val < list2.val:
                nxt = list1.next
                list1.next = dummy
                dummy = list1
                list1 = nxt
            else:
                nxt = list2.next
                list2.next = dummy
                dummy = list2
                list2 = nxt

        prev = None
        curr = dummy
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        return prev.next