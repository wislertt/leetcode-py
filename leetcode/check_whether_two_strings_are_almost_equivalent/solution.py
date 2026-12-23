from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(1), at most 26 distinct letters
    def check_almost_equivalent(self, word1: str, word2: str) -> bool:
        difference = Counter(word1)
        difference.subtract(word2)
        return all(abs(count) <= 3 for count in difference.values())
