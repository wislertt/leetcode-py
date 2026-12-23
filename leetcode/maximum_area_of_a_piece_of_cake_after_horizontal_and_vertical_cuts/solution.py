import itertools


class Solution:
    # Time: O(m log m + n log n) for m horizontal and n vertical cuts
    # Space: O(m + n)
    def max_area(self, h: int, w: int, horizontal_cuts: list[int], vertical_cuts: list[int]) -> int:
        def widest_gap(size: int, cuts: list[int]) -> int:
            edges = [0, *sorted(cuts), size]
            return max(b - a for a, b in itertools.pairwise(edges))

        mod = 1_000_000_007
        return widest_gap(h, horizontal_cuts) * widest_gap(w, vertical_cuts) % mod
