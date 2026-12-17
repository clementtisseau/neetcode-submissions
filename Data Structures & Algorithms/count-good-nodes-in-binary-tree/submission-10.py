# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        ans = 0

        def dfs(node, max_value):   # max value before this node
            nonlocal ans
            if not node:
                return
            if node.val >= max_value:
                ans += 1
            dfs(node.left, max(max_value, node.val))
            dfs(node.right, max(max_value, node.val))
        

        dfs(root, float('-inf'))
        return ans