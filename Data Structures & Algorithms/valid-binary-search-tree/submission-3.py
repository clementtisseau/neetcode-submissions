# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        is_valid = True

        def dfs(root, lb, ub):
            nonlocal is_valid
            if not root:
                return
            if root.val <= lb or root.val >= ub:        # we need val in ]lb, up[
                is_valid = False

            dfs(root.left, lb, min(ub, root.val))
            dfs(root.right, max(lb, root.val), ub)

        dfs(root, float('-inf'), float('inf'))
        return is_valid