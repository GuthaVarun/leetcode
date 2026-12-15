class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        d = {}

        for i in range(len(nums)):
            d[nums[i]] = d.get(nums[i], 0) + 1

        for i, j in d.items():
            if j > len(nums) // 2:
                return i