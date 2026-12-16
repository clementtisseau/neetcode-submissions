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
        # If we compute this value for every node, we'll found the diameter 

        def depthTree(root):
            if root:
                return max(depthTree(root.left), depthTree(root.right)) +1
            return 0
        
        def diameterRoot(root):
            if root:
                return depthTree(root.left) + depthTree(root.right)
            return 0

        to_visit = [root]
        max_diameter = 0
        while to_visit:
            visiting = to_visit[:]
            for n in visiting:
                diameter_n = diameterRoot(n)
                max_diameter = max(max_diameter, diameter_n)
                to_visit.remove(n)
                if n.left:
                    to_visit.append(n.left)
                if n.right:
                    to_visit.append(n.right)
        
        return max_diameter
