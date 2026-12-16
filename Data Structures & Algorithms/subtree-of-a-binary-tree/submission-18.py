# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def isSameTree(r1, r2):
            if r1 and r2:
                return r1.val == r2.val and isSameTree(r1.left, r2.left) and isSameTree(r1.right, r2.right)
            elif not r1 and not r2:
                return True
            else:
                return False

        to_visit= [root]
        while to_visit:
            visiting = to_visit[:]
            for n in visiting:
                if isSameTree(n, subRoot):
                    return True
                else:
                    to_visit.remove(n)
                    if n.left:
                        to_visit.append(n.left)
                    if n.right:
                        to_visit.append(n.right)

        return False 