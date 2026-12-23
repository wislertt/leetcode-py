from collections import Counter


class Solution:
    # Time: O(n + m)
    # Space: O(1), at most 26 distinct letters
    def min_steps(self, s: str, t: str) -> int:
        difference = Counter(s)
        difference.subtract(t)
        return sum(map(abs, difference.values()))
