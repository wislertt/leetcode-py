from collections import defaultdict
from math import comb


class Solution:
    # Time: O(k^2 * s * b) for k colors, s balls in total and at most b balls of a color
    # Space: O(k * s)
    def get_probability(self, balls: list[int]) -> float:
        total = sum(balls)
        half = total // 2
        # (balls in first box, distinct colors in first minus second) -> number of ways
        ways = {(0, 0): 1}
        for count in balls:
            next_ways: defaultdict[tuple[int, int], int] = defaultdict(int)
            for (size, diff), current in ways.items():
                for taken in range(min(count, half - size) + 1):
                    shift = (taken > 0) - (taken < count)
                    next_ways[size + taken, diff + shift] += current * comb(count, taken)
            ways = next_ways
        return ways.get((half, 0), 0) / comb(total, half)
