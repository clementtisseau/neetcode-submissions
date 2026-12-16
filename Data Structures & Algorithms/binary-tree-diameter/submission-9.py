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
        # Thus the diameter of the tree can be found by looking at all the nodes.

        # time : O(n) where n the number of nodes
        def depthTree(node):
            if node:
                return max(depthTree(node.left), depthTree(node.right)) + 1
            return 0
        
        diameter = 0
        to_visit = [root]
        while to_visit:
            next_visit = []
            for n in to_visit:
                diameter = max(diameter, depthTree(n.left)+depthTree(n.right))
                if n.left:
                    next_visit.append(n.left)
                if n.right:
                    next_visit.append(n.right)
            to_visit = next_visit
        
        return diameter
