# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def depthTree(node):
            if node:
                return max(depthTree(node.left), depthTree(node.right)) + 1
            return 0
        
        if root:
            if root.left and root.right:
                return (self.isBalanced(root.left) and self.isBalanced(root.right) and abs(depthTree(root.left) - depthTree(root.right)) <= 1)
            else:
                return abs(depthTree(root.left) - depthTree(root.right)) <= 1
        
        return True
