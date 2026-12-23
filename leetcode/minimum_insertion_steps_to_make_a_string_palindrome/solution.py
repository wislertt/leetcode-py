class Solution:
    # Time: O(n^2)
    # Space: O(n)
    def min_insertions(self, s: str) -> int:
        # row[j] is the answer for s[i:j + 1], built from the last start i back to the first
        row = [0] * len(s)
        for i in range(len(s) - 2, -1, -1):
            inner = 0  # answer for s[i + 1:j]
            for j in range(i + 1, len(s)):
                below = row[j]  # answer for s[i + 1:j + 1]
                row[j] = inner if s[i] == s[j] else 1 + min(below, row[j - 1])
                inner = below
        return row[-1]
