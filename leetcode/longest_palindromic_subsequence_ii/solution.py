class Solution:
    # Time: O(n^2)
    # Space: O(n)
    def longest_palindrome_subseq(self, s: str) -> int:
        # State of an interval: (best length, its outer char, best length with another outer char)
        empty = (0, "", 0)
        below = [empty] * len(s)
        for i in range(len(s) - 1, -1, -1):
            row = [empty] * len(s)
            for j in range(i + 1, len(s)):
                state = self._merge(below[j], row[j - 1])
                if s[i] == s[j]:
                    best, char, other = below[j - 1]
                    length = (other if char == s[i] else best) + 2
                    state = self._merge(state, (length, s[i], 0))
                row[j] = state
            below = row
        return below[-1][0]

    def _merge(self, a: tuple[int, str, int], b: tuple[int, str, int]) -> tuple[int, str, int]:
        if a[0] < b[0]:
            a, b = b, a
        return a[0], a[1], max(a[2], b[2] if a[1] == b[1] else b[0])
