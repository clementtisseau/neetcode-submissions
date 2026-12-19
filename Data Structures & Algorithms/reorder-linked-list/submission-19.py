# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return 
        # --- Cut the list in two parts ---
        # [0, 1, 2, 3, 4, 5, 6] -> [0, 1, 2, 3] and [4, 5, 6]
        # [0, 1, 2, 3, 4, 5] -> [0, 1, 2] and [3, 4, 5]
        curr = head
        sz = 0
        while curr:
            curr=curr.next
            sz += 1
        if sz <= 2:
            return
        n = ((sz+1)//2)     # the size of the first list. sz>=1 so n>=1
        curr = head
        for _ in range(n-1):
            curr = curr.next
        # at this point, curr is the last node of the first list
        list2 = curr.next
        curr.next = None
        # and now list2 is the first node of the second list

        # --- Reverse list2 ---
        prev = None
        curr = list2
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        list2 = prev

        # --- Merge the two lists w/ alternation ---
        # len(list1) = len(list2)+1 or len(list1) = len(list2)

        curr = head
        nxt = list2
        nxtnxt = head.next
        while nxt:
            curr.next = nxt
            curr = curr.next

            new_nxtnxt = nxt.next 
            nxt = nxtnxt 
            nxtnxt = new_nxtnxt


