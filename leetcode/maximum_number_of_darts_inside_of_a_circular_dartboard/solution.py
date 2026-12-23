import math


class Solution:
    # Time: O(n^2 log n)
    # Space: O(n)
    def num_points(self, darts: list[list[int]], r: int) -> int:
        eps = 1e-9
        best = 1
        for i, (x, y) in enumerate(darts):
            # Sweep the circle of radius r around dart i: each event is a possible center.
            events: list[tuple[float, int]] = []
            active = 1
            for j, (other_x, other_y) in enumerate(darts):
                dx, dy = other_x - x, other_y - y
                squared = dx * dx + dy * dy
                if i == j or squared > 4 * r * r:
                    continue
                theta = math.atan2(dy, dx)
                delta = math.acos(math.sqrt(squared) / (2 * r))
                start = (theta - delta - eps) % math.tau
                end = (theta + delta + eps) % math.tau
                if end < start:
                    active += 1
                events.extend([(start, 1), (end, -1)])
            events.sort(key=lambda event: (event[0], -event[1]))
            best = max(best, active)
            for _, step in events:
                active += step
                best = max(best, active)
        return best
