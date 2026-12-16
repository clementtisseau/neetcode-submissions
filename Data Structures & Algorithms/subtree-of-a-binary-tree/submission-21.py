# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        # time : O(max(n1, n2)), where n1, n2 the number of nodes
        def isSameTree(node1, node2):
            if node1 and node2:
                return (node1.val == node2.val and isSameTree(node1.left, node2.left) and isSameTree(node1.right, node2.right))
            elif not node1 and not node2:
                return True
            else:
                return False

        to_visit = [root]
        while to_visit:
            next_visit = []
            for n in to_visit:
                if isSameTree(n, subRoot):
                    return True
                if n.left:
                    next_visit.append(n.left)
                if n.right:
                    next_visit.append(n.right)
            to_visit = next_visit

        return False
                    