from collections import deque


class Solution:
    # Time: O(n)
    # Space: O(n)
    def find_max_value_of_equation(self, points: list[list[int]], k: int) -> int:
        # (x, y - x) pairs, y - x strictly decreasing from the front
        window: deque[tuple[int, int]] = deque()
        best: int | None = None
        for x, y in points:
            while window and x - window[0][0] > k:
                window.popleft()
            if window:
                value = x + y + window[0][1]
                best = value if best is None else max(best, value)
            while window and window[-1][1] <= y - x:
                window.pop()
            window.append((x, y - x))
        assert best is not None
        return best
