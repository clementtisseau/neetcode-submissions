# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def isSameTree(p, q):
            if p and q:
                return (p.val==q.val and isSameTree(p.left, q.left) and isSameTree(p.right, q.right))
            elif not p and not q:
                return True
            else:
                return False

        to_visit = [root]
        next_visit = []

        while to_visit:
            for n in to_visit:
                is_n = isSameTree(n, subRoot)
                if is_n:
                    return True
                if n.left:
                    next_visit.append(n.left)
                if n.right: 
                    next_visit.append(n.right)
            to_visit = next_visit
            next_visit = []
        
        return False
            


