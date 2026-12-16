# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def isSameTree(r1, r2):
            if not r1 and not r2:   # both are None
                return True
            elif not r1 or not r2:  # one of them only is None
                return False
            elif r1.val != r2.val:
                return False
            return (isSameTree(r1.left, r2.left) and isSameTree(r1.right, r2.right))
            
        to_test = [root]    
        while to_test:
            testing = to_test[:]
            for n in testing:
                is_it = isSameTree(n, subRoot)
                if is_it:
                    return True
                else:
                    to_test.remove(n)
                    if n.left:
                        to_test.append(n.left)
                    if n.right:
                        to_test.append(n.right)
        
        return False
