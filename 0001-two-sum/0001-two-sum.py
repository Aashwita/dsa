class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        count={}
        n = len(nums)
        for i in range(n):
            diff=target-nums[i]
            if diff in count:
                return [count[diff],i]
            count[nums[i]]=i