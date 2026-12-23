import itertools
import math


class Solution:
    # Time: O((X + 1) * (Y + 1) * n * Q), X, Y = largest tower coordinates, Q = largest quality
    # Space: O(1)
    def best_coordinate(self, towers: list[list[int]], radius: int) -> list[int]:
        max_x = max(x for x, _, _ in towers)
        max_y = max(y for _, y, _ in towers)

        def network_quality(point: tuple[int, int]) -> int:
            total = 0
            for x, y, q in towers:
                squared = (point[0] - x) ** 2 + (point[1] - y) ** 2
                if squared > radius * radius:
                    continue
                # floor(q / (1 + sqrt(squared))): largest k with k * sqrt(squared) <= q - k
                k = q // (1 + math.isqrt(squared))
                while k * k * squared > (q - k) ** 2:
                    k -= 1
                total += k
            return total

        # max keeps the first of equal values, and product yields in lexicographic order
        points = itertools.product(range(max_x + 1), range(max_y + 1))
        return list(max(points, key=network_quality))
