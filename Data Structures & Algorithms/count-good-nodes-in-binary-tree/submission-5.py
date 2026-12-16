# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        n_good_nodes = 0


        def dfs(node, max_so_far):
            nonlocal n_good_nodes
            
            if not node:
                return

            if node.val >= max_so_far:
                n_good_nodes += 1
            dfs(node.left, max(max_so_far, node.val))
            dfs(node.right, max(max_so_far, node.val))

        dfs(root, float('-inf'))
        return n_good_nodes