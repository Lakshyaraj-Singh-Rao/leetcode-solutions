class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        string = "abcdefgh"
        num = coordinates[1]

        val = 0
        for i in range(len(string)):
            if string[i] == coordinates[0]:
                val = i+1

        if ((val + int(num)) % 2 == 0):
            return False
        if ((val + int(num)) % 2 != 0):
            return True