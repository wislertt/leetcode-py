import math
import random


class Solution:
    # A circle is (x, y, q, d): center (x / d, y / d), radius sqrt(q) / d, all exact ints
    # Welzl's randomized incremental construction
    # Time: O(n) expected
    # Space: O(n)
    def outer_trees(self, trees: list[list[int]]) -> list[float]:
        points = [(x, y) for x, y in trees]
        random.Random(0).shuffle(points)

        x, y, q, d = self._through_two(points[0], points[0])
        for i, a in enumerate(points):
            if (a[0] * d - x) ** 2 + (a[1] * d - y) ** 2 <= q:
                continue
            x, y, q, d = self._through_two(a, a)
            for j in range(i):
                b = points[j]
                if (b[0] * d - x) ** 2 + (b[1] * d - y) ** 2 <= q:
                    continue
                x, y, q, d = self._through_two(a, b)
                for k in range(j):
                    c = points[k]
                    if (c[0] * d - x) ** 2 + (c[1] * d - y) ** 2 > q:
                        x, y, q, d = self._through_three(a, b, c)
        return [x / d, y / d, math.sqrt(q) / abs(d)]

    def _through_two(self, a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int, int, int]:
        q = (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
        return a[0] + b[0], a[1] + b[1], q, 2

    def _through_three(
        self, a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]
    ) -> tuple[int, int, int, int]:
        # Coordinates relative to a, never collinear when c lies outside the circle on a and b
        bx, by = b[0] - a[0], b[1] - a[1]
        cx, cy = c[0] - a[0], c[1] - a[1]
        d = 2 * (bx * cy - by * cx)
        b2, c2 = bx * bx + by * by, cx * cx + cy * cy
        ux, uy = cy * b2 - by * c2, bx * c2 - cx * b2
        return a[0] * d + ux, a[1] * d + uy, ux * ux + uy * uy, d
