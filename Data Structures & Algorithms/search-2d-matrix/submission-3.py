class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row_m, row_M = 0, (len(matrix)-1)
        row = (row_M+row_m)//2

        col_m, col_M = 0, len(matrix[0])-1
        col = (col_M+col_m)//2

        ans = matrix[row][col]
        while ans != target and row_m <= row_M:
            
            if ans > target: 
                if col_M > col_m:
                    # we cannot change row yet, we still explore this row
                    col_M = col - 1
                    col = (col_M+col_m)//2
                    ans = matrix[row][col]
                else:
                    # we've fully eplored this row, it is time to change row 
                    row_M = row - 1
                    row = (row_M+row_m)//2
                    col_m, col_M = 0, len(matrix[0])-1
                    col = (col_M+col_m)//2
                    ans = matrix[row][col]

            else:
                if col_M > col_m:
                    # we cannot change row yet, we still explore this row
                    col_m = col + 1
                    col = (col_M+col_m)//2
                    ans = matrix[row][col]
                else:
                    # we've fully eplored this row, it is time to change row
                    row_m = row + 1
                    row = (row_M+row_m)//2
                    col_m, col_M = 0, len(matrix[0])-1
                    col = (col_M+col_m)//2
                    ans = matrix[row][col]
        
        if ans == target:
            return True
        else:
            return False

            


