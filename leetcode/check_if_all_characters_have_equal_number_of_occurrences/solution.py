from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(1), at most 26 distinct letters
    def are_occurrences_equal(self, s: str) -> bool:
        return len(set(Counter(s).values())) == 1
