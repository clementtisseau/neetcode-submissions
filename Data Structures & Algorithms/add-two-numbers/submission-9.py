# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, None)
        prev_node = dummy

        r = 0
        while l1 or l2:
            if not l1:
                n = l2.val+r
                l2 = l2.next

            elif not l2:
                n = l1.val+r
                l1 = l1.next

            else:
                n = l1.val+l2.val+r
                l1 = l1.next
                l2 = l2.next

            new_node = ListNode(n%10, None)

            r = (n)//10     # 0 or 1

            prev_node.next = new_node
            prev_node = new_node
        
        if r>0:
            new_node = ListNode(r, None)

            prev_node.next = new_node
            prev_node = new_node

        return dummy.next
