# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        is_it = True

        def dfs(node, lb, ub):
            nonlocal is_it
            if not node:
                return
            if node.val <= lb or node.val >= ub:
                is_it = False
                return
            if is_it:
                dfs(node.left, lb, min(ub, node.val))
            if is_it:
                dfs(node.right, max(lb, node.val), ub)
                
            

        dfs(root, float('-inf'), float('inf'))
        return is_it