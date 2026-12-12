class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        #using boyer moore voting algorithm
        count = 0
        candidate = nums[0]

        for i in range(len(nums)):
            if nums[i] == candidate:
                count += 1

            if count == 0 and nums[i] != candidate:
                candidate = nums[i]

            if count > 0 and nums[i] != candidate:
                count -= 1

        return candidate