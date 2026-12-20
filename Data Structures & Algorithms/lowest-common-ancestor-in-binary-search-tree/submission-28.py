# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        # This is the desired solution. 
        # Each node = None if not an ancestor of p or q
        # node = p if ancestor of p but not q
        # node = q if ancestor of q but not p
        # node = node if ancestor of p and q

        if not root or root is p or root is q:
            return root
        
        anc_left = self.lowestCommonAncestor(root.left, p, q)
        anc_right = self.lowestCommonAncestor(root.right, p, q)

        if anc_left and anc_right:
            return root
        else:
            return anc_left or anc_right
