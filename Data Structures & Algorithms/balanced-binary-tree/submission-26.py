# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        is_balanced = True 

        def dfs(node):
            nonlocal is_balanced
            
            if not node:
                return 0

            l_d = dfs(node.left)
            r_d = dfs(node.right)
            depth_node = max(l_d, r_d) + 1
            if abs(l_d-r_d) > 1:
                is_balanced = False
            return depth_node

        dfs(root)
        return is_balanced