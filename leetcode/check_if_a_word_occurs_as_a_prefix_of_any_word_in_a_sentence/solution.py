class Solution:
    # Time: O(n + k * m) for sentence length n, k words, searchWord length m
    # Space: O(n) for the split words
    def is_prefix_of_word(self, sentence: str, search_word: str) -> int:
        for index, word in enumerate(sentence.split(), start=1):
            if word.startswith(search_word):
                return index
        return -1
