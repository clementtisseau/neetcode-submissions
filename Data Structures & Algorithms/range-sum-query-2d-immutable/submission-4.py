class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        r = len(matrix)
        c = len(matrix[0])
        self._prefix = [[0 for _ in range(c+1)] for _ in range(r+1)]
        for i in range(r):
            curr = 0
            for j in range(c):
                curr += matrix[i][j]
                self._prefix[i+1][j+1] = self._prefix[i][j+1] + curr

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return (self._prefix[row2+1][col2+1] - self._prefix[row2+1][col1]
                                             - self._prefix[row1][col2+1]
                                             + self._prefix[row1][col1])


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)