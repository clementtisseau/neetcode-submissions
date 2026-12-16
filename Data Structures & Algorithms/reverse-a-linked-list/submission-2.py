# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None:
            return None
        val, next_node = head.val, head.next
        curr_node = ListNode(val, None)

        while next_node != None:
            val, next_node = next_node.val, next_node.next
            curr_node = ListNode(val, curr_node)

        return curr_node