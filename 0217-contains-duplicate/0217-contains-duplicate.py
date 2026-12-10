class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        unique = set()

        for i in nums:
            if i not in unique:
                unique.add(i)

        if len(nums) != len(unique):
            return True

        return False
            