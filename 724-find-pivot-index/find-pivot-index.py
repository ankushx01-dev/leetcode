class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total=sum(nums)
        l=0
        for i in range(0,len(nums)):
            r=total-l-nums[i]
            if l==r:
                return i
            l+=nums[i]
        return -1