class Solution:
    # Time: O(n)
    # Space: O(1)
    def distance_between_bus_stops(self, distance: list[int], start: int, destination: int) -> int:
        total = 0
        between = 0
        low, high = min(start, destination), max(start, destination)
        for stop, length in enumerate(distance):
            total += length
            if low <= stop < high:
                between += length
        return min(between, total - between)
