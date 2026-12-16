# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        nums = []
        r = 0
        while l1 or l2:
            if l1:
                n1 = l1.val
            else:
                n1 = 0
            if l2:
                n2 = l2.val
            else:
                n2 = 0
            
            result = (n1+n2)+r
            curr = result%10
            r = (result)//10

            nums.append(curr)
            
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        
        if r > 0:
            nums.append(r)

        prev = None
        for n in nums[::-1]:
            curr = ListNode(n, prev)
            prev = curr

        return prev
            