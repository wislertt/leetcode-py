from itertools import groupby


class Solution:
    # Time: O(n)
    # Space: O(1)
    def is_decomposable(self, s: str) -> bool:
        pairs = 0
        for _, group in groupby(s):
            remainder = sum(1 for _ in group) % 3
            if remainder == 1:
                return False
            pairs += remainder == 2
        return pairs == 1
