class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        left = 0
        right = 1

        while right < len(nums):
            if nums[right] == nums[left]:
                nums.pop(right)
            else:
                left +=1
                right +=1
        
        
        print(len(nums))
        print("nums =",nums)
        return