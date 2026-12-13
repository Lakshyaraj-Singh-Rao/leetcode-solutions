class Solution:
    def maxAscendingSum(self, nums: list[int]) -> int:
        curr = nums[0]
        max_sum = nums [0]

        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                curr += nums[i]      # extend the run
            else:
                curr = nums[i]       # start a new run
            max_sum = max(max_sum, curr)

        return max_sum 