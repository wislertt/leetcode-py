class Solution:
    # Time: O(S + T) for S and T total letters in start_words and target_words
    # Space: O(n) for n start words
    def word_count(self, start_words: list[str], target_words: list[str]) -> int:
        def to_mask(word: str) -> int:
            mask = 0
            for char in word:
                mask |= 1 << (ord(char) - ord("a"))
            return mask

        masks = {to_mask(word) for word in start_words}
        count = 0
        for word in target_words:
            mask = to_mask(word)
            count += any(mask ^ (1 << (ord(char) - ord("a"))) in masks for char in word)
        return count
