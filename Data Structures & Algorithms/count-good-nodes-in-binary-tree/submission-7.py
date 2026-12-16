# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(node, max_so_far):
            
            if not node:
                return 0

            new_max = max(max_so_far, node.val)
            return dfs(node.left, new_max) + dfs(node.right, new_max) + int(node.val >= max_so_far)
             
                  

        return dfs(root, float('-inf'))
        