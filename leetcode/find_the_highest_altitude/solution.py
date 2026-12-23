class Solution:
    # Time: O(n)
    # Space: O(1)
    def largest_altitude(self, gain: list[int]) -> int:
        altitude = highest = 0
        for step in gain:
            altitude += step
            highest = max(highest, altitude)
        return highest
