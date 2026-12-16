# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:                    # if root is None, return 0
            return 0
        l_node, r_node = root.left, root.right
        if not l_node and not r_node: # if both children are None, return 1
            return 1
        else:
            return max(self.maxDepth(l_node), self.maxDepth(r_node)) + 1
        

