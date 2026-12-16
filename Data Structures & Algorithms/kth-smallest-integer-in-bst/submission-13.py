# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        visited = []
        set_visited = set()

        def dfs(node):
            nonlocal visited
            nonlocal set_visited
            if not node:
                return
            dfs(node.left)
            if (not node.left or (node.left.val in set_visited)): 
                visited.append(node.val)      
                set_visited.add(node.val)
            dfs(node.right)
            

        dfs(root)

        return visited[k-1]