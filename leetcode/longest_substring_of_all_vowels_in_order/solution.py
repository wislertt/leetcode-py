import itertools


class Solution:
    # Time: O(n)
    # Space: O(1)
    def longest_beautiful_substring(self, word: str) -> int:
        best = 0
        length = 1
        distinct = 1
        for prev, char in itertools.pairwise(word):
            if char < prev:
                length = 1
                distinct = 1
            else:
                length += 1
                distinct += char != prev
            if distinct == 5:
                best = max(best, length)
        return best
