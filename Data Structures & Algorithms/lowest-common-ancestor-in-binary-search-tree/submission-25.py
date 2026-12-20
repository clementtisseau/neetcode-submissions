# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        # def dfs(node):
        #     if not node:
        #         return
        #     if node is p or node is q:
        #         return node

            
        #     # node is not None, nor p, nor q. Its value will depends entirely on its children
        #     l = dfs(node.left)
        #     r = dfs(node.right)

        #     if (l is p and r is q) or (l is q and r is p):  # this is the LCA
        #         return node
            
        #     else: # all the other case are here. 
        #         # The only case where they both are not None is when they are p and q.  
        #         return l or r
        
        # return dfs(root)

        if not root:
            return
        elif root is p or root is q:
            return root
        else:
            l = self.lowestCommonAncestor(root.left, p, q)
            r = self.lowestCommonAncestor(root.right, p, q)
            if (l is p and r is q) or (l is q and r is p):
                return root
            else:
                return l or r 
