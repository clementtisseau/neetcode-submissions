# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        # return None if node is not an ancestor of p nor q
        # return p if node is an ancestor of p but not q
        # return q if node is an ancestor of q but not p
        def dfs(node):
            if not node:
                return None
            if node.val == p.val:
                return p
            elif node.val == q.val:
                return q
            else:
                l = dfs(node.left)
                r = dfs(node.right)
                if l and r: # They are both not None => it means they are p and q
                    return node
                else:       # One of them is not None => bring up this value
                            # Both are None => it stays None 
                    return l or r

        return dfs(root)