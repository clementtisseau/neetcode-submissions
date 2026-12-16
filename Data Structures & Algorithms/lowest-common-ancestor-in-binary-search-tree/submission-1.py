# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        def isDescendant(node, p):
            # is p a descendant of node ? 
            # if p is a descendant of node, it is either a direct children of node, or it is a descendant of one of its children
            if not node:
                return False
            if node.left == p or node.right == p or node == p:
                return True
            else:
                return isDescendant(node.left, p) or isDescendant(node.right, p)

        lca = root
        to_test = [root]
        while to_test:
            next_test = []
            for n in to_test:
                if isDescendant(n, p) and isDescendant(n, q):
                    lca = n
                    next_test.append(n.left)
                    next_test.append(n.right)
                else:
                    pass
            to_test = next_test
        
        return lca