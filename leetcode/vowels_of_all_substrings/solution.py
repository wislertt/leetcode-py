class Solution:
    # Time: O(n)
    # Space: O(1)
    def count_vowels(self, word: str) -> int:
        # A vowel at index i lies in (i + 1) * (n - i) substrings
        n = len(word)
        return sum((i + 1) * (n - i) for i, char in enumerate(word) if char in "aeiou")
