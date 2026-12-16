# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        max_depth = 0
        res = []

        def depthRightSearch(root, curr_depth):
            nonlocal max_depth
            nonlocal res
            
            if root:
                if curr_depth > max_depth:
                    res.append(root.val)
                max_depth = max(max_depth, curr_depth)
                r, _ = depthRightSearch(root.right, curr_depth+1)
                l, _ = depthRightSearch(root.left, curr_depth+1)
                depth = max(r , l) + 1
                return depth, curr_depth
            return 0, curr_depth

        
        depthRightSearch(root, 1)
        return res