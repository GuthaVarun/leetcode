class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        result =[]
        r =0
        for i in range(len(nums)):
            r+=nums[i]
            result.append(r)
        return result

