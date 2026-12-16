# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head

        while slow is not None:
            slow = slow.next
            if fast is not None:
                fast = fast.next
            else:
                return False
            if fast is not None:
                fast = fast.next
            else:
                return False
            if slow is fast:
                return True
        return False