from itertools import pairwise


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def minimum_abs_difference(self, arr: list[int]) -> list[list[int]]:
        ordered = sorted(arr)
        smallest = min(b - a for a, b in pairwise(ordered))
        return [[a, b] for a, b in pairwise(ordered) if b - a == smallest]
