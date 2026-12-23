class Solution:
    # Time: O(1)
    # Space: O(1)
    def angle_clock(self, hour: int, minutes: int) -> float:
        # The hour hand also moves 0.5 degrees per minute.
        hour_angle = (hour % 12) * 30 + minutes * 0.5
        gap = abs(hour_angle - minutes * 6)
        return min(gap, 360 - gap)
