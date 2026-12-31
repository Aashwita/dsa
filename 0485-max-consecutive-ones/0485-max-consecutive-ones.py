class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        n = len(nums)
        num1,num2=0,0


        for i in range(n):
            if nums[i]==1:
                num1+=1
                if num1>num2:
                    num2=num1
            else:
                num1=0
        return num2