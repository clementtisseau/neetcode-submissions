# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []

        if not root:
            return []

        to_visit = {root:root.val}
        while to_visit:
            ans.append(list(to_visit.values()))
            next_visit = {}
            for n in to_visit:
                if n.left:
                    next_visit[n.left] = n.left.val
                if n.right:
                    next_visit[n.right] = n.right.val
            to_visit = next_visit
        
        return ans