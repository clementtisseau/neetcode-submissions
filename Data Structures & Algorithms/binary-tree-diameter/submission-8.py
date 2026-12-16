# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # every path has a "root node"
        # for any given node, depth(node.left)+depth(node.right) gives the longest path that has node as a "root node"
        # If we compute this value for every node, we'll found the diameter. O(n²) Solution

        # Instead, 

        max_diameter = 0

        def depthTree(root):
            nonlocal max_diameter
            if root:
                l_depth, r_depth = depthTree(root.left), depthTree(root.right)
                diameter = l_depth + r_depth
                max_diameter = max(max_diameter, diameter)
                return max(l_depth, r_depth) + 1
            return 0
        
        depthTree(root)
        return max_diameter
        

        