import itertools


class Solution:
    # Time: O(a * n) for a = 52 letters, since each recursion level drops at least one letter
    # Space: O(a * n) for the slices, sets and cut lists along the recursion
    def longest_nice_substring(self, s: str) -> str:
        chars = set(s)
        cuts = [i for i, c in enumerate(s) if c.swapcase() not in chars]
        if not cuts:
            return s
        best = ""
        for left, right in itertools.pairwise((-1, *cuts, len(s))):
            piece = self.longest_nice_substring(s[left + 1 : right])
            if len(piece) > len(best):
                best = piece
        return best
