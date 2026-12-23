from collections import defaultdict
from itertools import pairwise


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def split_painting(self, segments: list[list[int]]) -> list[list[int]]:
        delta: defaultdict[int, int] = defaultdict(int)
        for start, end, color in segments:
            delta[start] += color
            delta[end] -= color

        painting: list[list[int]] = []
        mix = 0
        # Colors are distinct, so the mixed set changes at every endpoint, even if the sum does not
        for left, right in pairwise(sorted(delta)):
            mix += delta[left]
            if mix:
                painting.append([left, right, mix])
        return painting
