class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        size_arr =[]
        sum = 0
        left = 0
        right= 0
        
        while(left <= right):
            if(sum < target):
                if right == len(nums):
                    break
                sum += nums[right]
                right += 1
            if(sum >= target):
                size = right - left
                size_arr.append(size)
                sum -= nums[left]
                left += 1

        if not size_arr:
            return 0
        return min(size_arr) 