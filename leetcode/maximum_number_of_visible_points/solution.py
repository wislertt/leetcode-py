import math


class Solution:
    # Turns that are multiples of 45 degrees, keyed by the signs of (cross, dot).
    EXACT_TURNS: tuple[tuple[tuple[int, int], int], ...] = (
        ((0, 1), 0),
        ((1, 1), 45),
        ((1, 0), 90),
        ((1, -1), 135),
        ((0, -1), 180),
        ((-1, -1), 225),
        ((-1, 0), 270),
        ((-1, 1), 315),
    )

    # Time: O(n log n) for n points: sorting, then a linear two-pointer sweep
    # Space: O(n)
    def visible_points(self, points: list[list[int]], angle: int, location: list[int]) -> int:
        px, py = location
        vectors = [(x - px, y - py) for x, y in points if x != px or y != py]
        vectors.sort(key=lambda v: math.atan2(v[1], v[0]))
        exact = dict(self.EXACT_TURNS)

        def fits(u: tuple[int, int], v: tuple[int, int]) -> bool:
            dot = u[0] * v[0] + u[1] * v[1]
            cross = u[0] * v[1] - u[1] * v[0]
            # Only multiples of 45 can equal an integer angle, and integers decide those
            if cross == 0 or dot == 0 or abs(cross) == abs(dot):
                signs = ((cross > 0) - (cross < 0), (dot > 0) - (dot < 0))
                return exact[signs] <= angle
            return math.degrees(math.atan2(cross, dot)) % 360 <= angle

        count = len(vectors)
        end = best = 0
        for start in range(count):
            while end < start + count and fits(vectors[start], vectors[end % count]):
                end += 1
            best = max(best, end - start)
        return best + len(points) - count
