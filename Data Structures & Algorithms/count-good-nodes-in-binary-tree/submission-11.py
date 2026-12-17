# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        n_good = 0
        
        def dfs(node, max_value):
            nonlocal n_good
            if not node:
                return
            
            if node.val >= max_value:
                n_good += 1
            
            dfs(node.left, max(max_value, node.val))
            dfs(node.right, max(max_value, node.val))

        dfs(root, float('-inf'))
        return n_good
