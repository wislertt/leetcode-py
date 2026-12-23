from collections import Counter
from string import ascii_lowercase


class Solution:
    # Time: O(n + m)
    # Space: O(1)
    def min_characters(self, a: str, b: str) -> int:
        count_a = Counter(a)
        count_b = Counter(b)
        best = len(a) + len(b) - max((count_a + count_b).values())
        below_a = below_b = 0
        # Each split puts one string at or below the letter and the other above it.
        for letter in ascii_lowercase[:-1]:
            below_a += count_a[letter]
            below_b += count_b[letter]
            best = min(best, len(a) - below_a + below_b, len(b) - below_b + below_a)
        return best
