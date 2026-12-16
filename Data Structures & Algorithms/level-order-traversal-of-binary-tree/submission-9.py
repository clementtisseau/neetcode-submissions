# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        ans = [[root.val]]

        to_visit = [root]
        while to_visit:
            level_ans = []
            next_visit = []
            for n in to_visit:
                if n.left:
                    level_ans.append(n.left.val)
                    next_visit.append(n.left)
                if n.right:
                    level_ans.append(n.right.val)
                    next_visit.append(n.right)
            if level_ans:
                ans.append(level_ans)
            to_visit = next_visit
        
        return ans