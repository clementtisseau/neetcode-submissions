# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode()
        tail = dummy

        if list1 is None and list2 is None:
            return None

        while list1 is not None or list2 is not None:
            if list1 is None:
                nxt = list2.next
                tail.next = list2
                tail = tail.next
                list2 = nxt
                continue
            elif list2 is None:
                nxt = list1.next
                tail.next = list1
                tail = tail.next
                list1 = nxt
                continue
            if list1.val < list2.val:           # we attach dummy to list1, and move dummy. 
                nxt = list1.next
                tail.next = list1
                tail = tail.next
                list1 = nxt
            else:
                nxt = list2.next
                tail.next = list2
                tail = tail.next
                list2 = nxt
        
        return dummy.next

                
            
        