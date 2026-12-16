# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = 0 

        def depthTree(node):
            nonlocal best
            if not node:
                return 0
            l, r = depthTree(node.left), depthTree(node.right)
            best = max(best, l+r)
            return max(l, r) + 1

        depthTree(root)
        return best