class Solution:
    # Time: O(n * m) for n sentences of at most m characters
    # Space: O(1)
    def most_words_found(self, sentences: list[str]) -> int:
        return max(sentence.count(" ") for sentence in sentences) + 1
