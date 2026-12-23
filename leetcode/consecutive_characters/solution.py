import itertools


class Solution:
    # Time: O(n)
    # Space: O(1)
    def max_power(self, s: str) -> int:
        best = run = 1
        for prev, char in itertools.pairwise(s):
            run = run + 1 if char == prev else 1
            best = max(best, run)
        return best
