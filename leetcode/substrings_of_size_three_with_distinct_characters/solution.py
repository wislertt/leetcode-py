class Solution:
    # Time: O(n)
    # Space: O(1)
    def count_good_substrings(self, s: str) -> int:
        return sum(
            s[i] != s[i + 1] and s[i] != s[i + 2] and s[i + 1] != s[i + 2]
            for i in range(len(s) - 2)
        )
