from collections import Counter


class Solution:
    # n = len(words1), m = len(words2), k = max word length
    # Time: O((n + m) * k)
    # Space: O((n + m) * k)
    def count_words(self, words1: list[str], words2: list[str]) -> int:
        first = Counter(words1)
        second = Counter(words2)
        return sum(1 for word, count in first.items() if count == 1 and second[word] == 1)
