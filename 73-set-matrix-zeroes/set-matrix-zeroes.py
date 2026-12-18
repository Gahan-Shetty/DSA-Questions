class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n=len(matrix)
        m=len(matrix[0])

        firstRowimpacted=False
        firstColimpacted=False

        for j in range(0,m):
                if matrix[0][j]==0:
                    firstRowimpacted=True
                    break
        for i in range(0,n):
                if matrix[i][0]==0:
                    firstColimpacted=True
                    break
        
        for i in range(1,n):
            for j in range(1,m):
                if matrix[i][j]==0:
                    matrix[i][0]=0
                    matrix[0][j]=0

        for i in range(1,n):
            for j in range(1,m):
                if matrix[i][0]==0 or matrix[0][j]==0:
                    matrix[i][j]=0

        if firstRowimpacted:
            for j in range(0,m):
                matrix[0][j]=0

        if firstColimpacted:
            for i in range(0,n):
                matrix[i][0]=0
        