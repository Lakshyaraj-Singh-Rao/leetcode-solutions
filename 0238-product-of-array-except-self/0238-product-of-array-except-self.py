class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        left  = 1
        right = 1

        product = [1] * len(nums)

        for i in range(len(nums)):
            product[i] = product[i] * left
            left = left * nums[i]

        for j in range(len(nums)-1,-1, -1):
            product[j] = product[j] * right
            right = right * nums[j]

        return product