from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(1), at most 26 letters are counted
    def min_steps(self, s: str, t: str) -> int:
        return (Counter(s) - Counter(t)).total()
