class Solution:
    def reverse(self,i,j,grid):
        row=len(grid)
        col=len(grid[0])

        while i<j:
            grid[i//col][i%col],grid[j//col][j%col]=grid[j//col][j%col],grid[i//col][i%col]
            i+=1
            j-=1

    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        row=len(grid)
        col=len(grid[0])
        n=row*col

        k=k%n #normalising in case k is more than the size

        self.reverse(0,n-1,grid)
        self.reverse(0,k-1,grid)
        self.reverse(k,n-1,grid)

        return grid
