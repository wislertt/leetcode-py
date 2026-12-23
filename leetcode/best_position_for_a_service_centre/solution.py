import math
from collections.abc import Callable


class Solution:
    # Time: O(n * log^2(r / eps)), r is the coordinate range and eps the precision
    # Space: O(1)
    def get_min_dist_sum(self, positions: list[list[int]]) -> float:
        # The sum of distances is convex, and so is its minimum over y as a function of x
        def convex_min(cost: Callable[[float], float]) -> float:
            low, high = 0.0, 100.0
            for _ in range(60):
                third = (high - low) / 3
                left, right = low + third, high - third
                if cost(left) < cost(right):
                    high = right
                else:
                    low = left
            return cost(low)

        def best_for_x(x: float) -> float:
            return convex_min(lambda y: sum(math.dist((x, y), p) for p in positions))

        return convex_min(best_for_x)
