from itertools import accumulate


class Solution:
    # Time: O(n)
    # Space: O(n)
    def max_product(self, s: str) -> int:
        prefix = self._longest_in_prefixes(s)
        suffix = self._longest_in_prefixes(s[::-1])[::-1]
        return max(left * right for left, right in zip(prefix[:-1], suffix[1:], strict=True))

    def _longest_in_prefixes(self, s: str) -> list[int]:
        """Return, for each i, the longest odd palindrome length inside s[: i + 1]."""
        n = len(s)
        radius = [0] * n
        ending_at = [1] * n
        center = right = 0
        # Manacher: reuse the mirrored radius inside the rightmost palindrome found so far.
        for i in range(n):
            r = min(radius[2 * center - i], right - i) if i < right else 0
            while r < i and i + r + 1 < n and s[i - r - 1] == s[i + r + 1]:
                r += 1
            radius[i] = r
            if i + r > right:
                center, right = i, i + r
            ending_at[i + r] = max(ending_at[i + r], 2 * r + 1)
        # A palindrome ending at i + 1 leaves one that is 2 shorter ending at i.
        for i in range(n - 2, -1, -1):
            ending_at[i] = max(ending_at[i], ending_at[i + 1] - 2)
        return list(accumulate(ending_at, max))
