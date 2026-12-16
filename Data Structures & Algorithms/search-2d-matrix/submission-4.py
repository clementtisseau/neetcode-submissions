class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        m, M = 0, rows*cols-1

        idx = ((M+m)//2)
        ans = matrix[idx//cols][(idx%cols)]

        while ans != target and m <= M:

            if ans < target:
                m = idx + 1
                idx = ((M+m)//2)
                ans = matrix[idx//cols][(idx%cols)]
            else:
                M = idx - 1
                idx = ((M+m)//2)
                ans = matrix[idx//cols][(idx%cols)]
        
        if ans == target:
            return True
        else:
            return False