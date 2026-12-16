# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        result = []
        to_visit = [root]

        while to_visit:
            result.append(to_visit[-1].val) # we add the righteous node to result
            
            next_visit = []
            for n in to_visit:          # we 
                if n.left:
                    next_visit.append(n.left)
                if n.right:
                    next_visit.append(n.right)
            to_visit = next_visit

        return result
                

        