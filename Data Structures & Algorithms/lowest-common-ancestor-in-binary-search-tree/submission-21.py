# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        if not root or root is p or root is q:
            return root
        
        l = self.lowestCommonAncestor(root.left, p, q)
        r = self.lowestCommonAncestor(root.right, p, q)

        if (l is p and r is q) or (l is q and r is p):
            return root
        else:
            return l or r


# class Solution:
#     def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

#         def dfs(node):
#             if not node:
#                 return None
#             if node is p or node is q:
#                 return node

#             l = dfs(node.left)      # l and r can be : None, p, q or the lca
#             r = dfs(node.right)
#             if (l is p and q is r) or (l is q and r is p):  # l=p, r=q OR l=q,r=p
#                 return node
#             else:                                           # l and r None -> None
#                 return l or r                               # l None, r not None -> r
#                                                             # l not None, r None -> l
#                                                             # all the other cases are impossible
#         return dfs(root)