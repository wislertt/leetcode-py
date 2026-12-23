from math import comb


class Solution:
    # Time: O(1)
    # Space: O(1)
    def count_vowel_strings(self, n: int) -> int:
        # Stars and bars: choose where the 4 vowel changes go among n + 4 slots.
        return comb(n + 4, 4)
