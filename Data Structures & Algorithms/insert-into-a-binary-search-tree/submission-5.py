# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root:
            return TreeNode(val)
        def dfs(node, lb, ub):
            if not node:
                return
            
            if not node.left and lb < val < min(ub, node.val):
                node.left = TreeNode(val)
                return
            else:
                dfs(node.left, lb, min(ub, node.val))

            if not node.right and max(lb, node.val) < val < ub:
                node.right = TreeNode(val)
                return
            else:
                dfs(node.right, max(lb, node.val), ub)
            
        dfs(root, float('-inf'), float('inf'))
        return root
