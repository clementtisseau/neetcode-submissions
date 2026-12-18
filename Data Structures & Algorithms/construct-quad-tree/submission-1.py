"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        n = len(grid)

        # prefix[i][j] = sum of grid[0..i-1][0..j-1]
        prefix = [[0] * (n + 1) for _ in range(n + 1)]
        for i in range(n):
            for j in range(n):
                prefix[i+1][j+1] = prefix[i][j+1] + prefix[i+1][j] - prefix[i][j] + grid[i][j]

        def square_sum(i, j, size):
            return (prefix[i+size][j+size] - prefix[i][j+size]
                    - prefix[i+size][j] + prefix[i][j])

        def build(i, j, size):
            s = square_sum(i, j, size)
            if s == 0 or s == size * size:
                return Node(val=(s > 0), isLeaf=True)
            h = size // 2
            return Node(False, False,
                        build(i, j, h), build(i, j + h, h),
                        build(i + h, j, h), build(i + h, j + h, h))

        return build(0, 0, n)
        
