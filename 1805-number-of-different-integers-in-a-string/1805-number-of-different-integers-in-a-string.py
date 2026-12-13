class Solution:
    def numDifferentIntegers(self, word: str) -> int:
        nums = set()

        num = ""
        for i in word:
            if i.isdigit():
                num = num + i
            
            elif num:
                nums.add(int(num))   #this thing will run in elif, so the numbers at end will be ignored
                num = ""

        if num:
            nums.add(int(num))

        return len(nums)
               