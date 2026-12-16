# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def sameTree(p, q):
            if not p and not q:
                return True
            if p and q:
                return (p.val == q.val and sameTree(p.left, q.left) and sameTree(p.right, q.right))
            else:
                return False

        # BFS
        to_visit = [root]
        while to_visit:
            next_visit = []
            for n in to_visit:
                if sameTree(n, subRoot):
                    return True
                if n.left:
                    next_visit.append(n.left)
                if n.right:
                        next_visit.append(n.right)
            to_visit = next_visit
        
        return False
