# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        def isDescendant(root, p):
            if root:
                if root is p:
                    return True
                return isDescendant(root.left, p) or isDescendant(root.right, p)
            return False
        
        to_visit = [root]
        lca = root
        while to_visit:
            next_visit = []
            for n in to_visit:
                if isDescendant(n, p) and isDescendant(n, q):
                    next_visit.append(n.left)
                    next_visit.append(n.right)
                    lca = n
                    break   # only one child can be ancestor of p AND q, so we stop
            to_visit = next_visit
                    
        
        return lca