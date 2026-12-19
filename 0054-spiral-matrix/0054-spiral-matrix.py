class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m=len(matrix)
        n=len(matrix[0])
        res=[]
        top=0
        down=m-1
        left=0
        right=n-1
        
        dir = 0
        #dir 0 then left to right cons top
        #dir 1 then top to down cons right
        #dir 2 then right to left cons down
        #dir 3 then down to top cons left

        while top<=down and left<=right:
            if dir == 0 :
                for i in range(left,right+1):
                    res.append(matrix[top][i])
                top+=1

            if dir == 1 :
                for i in range(top,down+1):
                    res.append(matrix[i][right])
                right-=1

            if dir == 2 :
                for i in range(right,left-1,-1):
                    res.append(matrix[down][i])
                down-=1

            if dir == 3 :
                for i in range(down,top-1,-1):
                    res.append(matrix[i][left])
                left+=1
            
            dir+=1

            if dir == 4:
                dir=0
            
            

        return res
