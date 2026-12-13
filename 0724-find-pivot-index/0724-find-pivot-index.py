class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        sum = 0
        for i in range(len(nums)):
            sum += nums[i]

        left = 0
        right = sum

        for i in range(len(nums)):
            if i == 0:
                left = 0
            if i > 0:
                left += nums[i -1]    #must have to exclude the current element from left sum

            right -= nums[i]

            if left == right:
                return i

        return -1