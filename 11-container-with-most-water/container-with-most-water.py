class Solution:
    def maxArea(self, height: list[int]) -> int:
        n=len(height)
        i,j = 0,n-1
        minheight=0
        maxA=0
        area=0

        while i <j:
            width=j-i
            minheight=min(height[i],height[j])

            area=width*minheight
            maxA=max(maxA,area)

            if height[i]<height[j]:
                i+=1
            else:
                j-=1
            
        return maxA
