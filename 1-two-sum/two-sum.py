class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d={}
        for i in range(len(nums)):
            r=target-nums[i]
            if r in d:
                return [d[r],i]
            else:
                d[nums[i]]=i