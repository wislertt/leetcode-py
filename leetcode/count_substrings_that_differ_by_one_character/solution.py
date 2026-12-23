class Solution:
    # Time: O(n * m)
    # Space: O(1)
    def count_substrings(self, s: str, t: str) -> int:
        total = 0
        # Walk each diagonal (start offset of s against t) once.
        for offset in range(1 - len(s), len(t)):
            exact = 0  # common suffixes here with no differing character
            one_diff = 0  # common suffixes here with exactly one differing character
            for i in range(max(0, -offset), min(len(s), len(t) - offset)):
                if s[i] == t[i + offset]:
                    exact += 1
                else:
                    exact, one_diff = 0, exact + 1
                total += one_diff
        return total
