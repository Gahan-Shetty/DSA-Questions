class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        ans={}
        for i,num in enumerate(nums,start=0) :
            if num not in ans:
                ans[num]=i
            else:
                return True

        return False