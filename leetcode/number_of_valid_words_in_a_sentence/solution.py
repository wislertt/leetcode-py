import re


class Solution:
    # Time: O(n)
    # Space: O(n)
    def count_valid_words(self, sentence: str) -> int:
        word = re.compile(r"(?:[a-z]+(?:-[a-z]+)?)?[!.,]?")
        return sum(word.fullmatch(token) is not None for token in sentence.split())
