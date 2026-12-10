class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        c=float('-inf')
        mx=float('-inf')
        for i in range(0,len(nums)):
            c=max(nums[i],c+nums[i])
            mx=max(mx,c)
        return mx