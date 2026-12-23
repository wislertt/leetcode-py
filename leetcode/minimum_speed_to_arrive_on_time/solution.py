class Solution:
    # Time: O(n log V), V = 10^7 is the largest possible speed
    # Space: O(1)
    def min_speed_on_time(self, dist: list[int], hour: float) -> int:
        # Hundredths of an hour as an int keep every comparison exact
        limit = round(hour * 100)
        last = len(dist) - 1
        # Each train but the last takes at least 1 hour, and the last takes more than 0
        if limit <= 100 * last:
            return -1

        low, high = 1, 10_000_000
        while low < high:
            speed = (low + high) // 2
            whole_hours = 0
            for i in range(last):
                whole_hours += (dist[i] + speed - 1) // speed
            if 100 * (whole_hours * speed + dist[last]) <= limit * speed:
                high = speed
            else:
                low = speed + 1
        return low
