class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        height = [0]
        altitude = 0
        for i in range(len(gain)):
            altitude += gain[i]
            height.append(altitude)

        return max(height)