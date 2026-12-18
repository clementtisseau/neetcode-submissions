# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        is_bal = True

        def height(node):
            nonlocal is_bal
            if not node:
                return 0
            h_l = height(node.left)
            h_r = height(node.right)
            if abs(h_l - h_r) > 1:
                is_bal = False

            return max(h_l, h_r) + 1

        height(root)
        return is_bal
            
        