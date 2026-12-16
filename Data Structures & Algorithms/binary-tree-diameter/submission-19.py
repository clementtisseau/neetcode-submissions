# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Let's call the diameter of a node, the longest path that has the node as a root
        # We don't want to compute the diameter of each node from top to bottom,
        # we'll recompute many things several time

        max_diameter = 0

        def maxDepth(node):
            nonlocal max_diameter
            if not node:
                return 0
            diameter_node = maxDepth(node.left) + maxDepth(node.right)
            max_diameter = max(max_diameter, diameter_node)
            return max(maxDepth(node.left), maxDepth(node.right)) + 1

        
        maxDepth(root)
        return max_diameter
                

        