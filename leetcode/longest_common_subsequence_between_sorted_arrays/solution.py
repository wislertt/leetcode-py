from collections import Counter


class Solution:
    # Time: O(N), N = total number of elements
    # Space: O(U), U = number of distinct values, output included
    def longest_common_subsequence(self, arrays: list[list[int]]) -> list[int]:
        # strictly increasing rows hold a value at most once, so count == rows means in all
        counts = Counter(value for row in arrays for value in row)
        return [value for value in arrays[0] if counts[value] == len(arrays)]
