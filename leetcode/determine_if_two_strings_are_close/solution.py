from collections import Counter


class Solution:
    # Time: O(n + m + k log k), n = len(word1), m = len(word2), k = distinct letters (<= 26)
    # Space: O(k)
    def close_strings(self, word1: str, word2: str) -> bool:
        first, second = Counter(word1), Counter(word2)
        return first.keys() == second.keys() and sorted(first.values()) == sorted(second.values())
