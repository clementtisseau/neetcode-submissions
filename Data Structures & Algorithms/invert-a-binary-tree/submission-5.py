# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        invert_set = {root}
        if root is None:
            return root

        while invert_set:
            new_set = set()
            for n in invert_set:
                l, r = n.left, n.right
                n.left, n.right = r, l
                new_set.add(n.left)
                new_set.add(n.right)
            invert_set = new_set
            if None in invert_set:
                invert_set.remove(None)
        
        return root