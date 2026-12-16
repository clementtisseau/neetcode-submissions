# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = 0

        def depthOfTree(node):
            nonlocal best
            if not node:
                return 0
            left = depthOfTree(node.left)
            right = depthOfTree(node.right)
            best = max(best, left + right)
            return max(left, right) + 1

        depthOfTree(root)
        return best
