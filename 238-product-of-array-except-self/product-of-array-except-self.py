class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        res=[1]*n

        for i in range(1,len(nums)):
            res[i]=res[i-1]*nums[i-1]

        rp=1  #right pointer

        for i in range(n-1,-1,-1):
            res[i]=res[i]*rp
            rp=rp*nums[i]
        
        return res