# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        # Any given path in a binary tree has a "root node"
        # and the length of this path is depth(root_node.left) + depth(root_node.right).
        # We call the length of this path for a node, the diameter of the node. 
        
        max_diameter = 0

        def depthTree(node):
            nonlocal max_diameter
            if node:
                l_d, r_d = depthTree(node.left), depthTree(node.right)
                diameter_node = l_d + r_d
                max_diameter = max(max_diameter, diameter_node)
                return max(l_d, r_d) + 1
            return 0

        depthTree(root)
        return max_diameter