class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])

        lo, hi = 0, m*n-1

        def coord(idx):
            return (idx//n, idx%n)

        while lo<=hi:
            mid = (lo+hi)//2

            mid_i,mid_j = coord(mid)

            if matrix[mid_i][mid_j] == target:
                return True
            elif matrix[mid_i][mid_j]<target:
                lo = mid+1
            else: # matrix[mid_i][mid_j]>target:
                hi = mid-1
        
        return False