from itertools import pairwise


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def can_make_arithmetic_progression(self, arr: list[int]) -> bool:
        ordered = sorted(arr)
        step = ordered[1] - ordered[0]
        return all(b - a == step for a, b in pairwise(ordered))
