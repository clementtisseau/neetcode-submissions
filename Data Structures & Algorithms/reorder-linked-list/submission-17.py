# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        dummy = ListNode(0, head)
        # --- Split the list in two. 
        # If (excluding the 0) the length is even 2k : [0, 1, ..., k], [k+1, ..., 2k]
        # if it is odd 2k+1 : [0, 1, ..., k], [k+1, ..., 2k+1]
        slow = fast = dummy
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        # at the end of this, slow is the last node of first list. 
        snd_head = slow.next
        slow.next = None

        # --- Reverse 2nd list
        prev = None
        curr = snd_head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        snd_head = prev

        # --- Merge the two lists in alternance
        while head and snd_head:
            nxt = head.next
            
            head.next = snd_head

            head = snd_head
            snd_head = nxt
            

