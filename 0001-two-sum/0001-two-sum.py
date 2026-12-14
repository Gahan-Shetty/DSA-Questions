class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ans={}

        for i in range(len(nums)):
            rem=target-nums[i]

            if rem in ans:
                return [ans[rem],i]
            
            ans[nums[i]]=i

        return []