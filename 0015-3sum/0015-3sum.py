class Solution:
    def twosum(self,target,nums,i,j,res):
        while i<j:
            if nums[i]+nums[j]>target:
                j-=1
            elif nums[i]+nums[j]<target:
                i+=1
            else:
                while i<j and nums[i]==nums[i+1]:
                    i+=1
                while i<j and nums[j]==nums[j-1]:
                    j-=1

                res.append([-target,nums[i],nums[j]])

                i+=1
                j-=1

    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)
        res=[]
        if n <3:
            return []
        nums.sort()


        for i in range(n-2): #for fixing n1
            if i>0 and nums[i]==nums[i-1]:
                continue
        
            n1=nums[i]
            target=-n1

            self.twosum(target,nums,i+1,n-1,res)
            
        return res