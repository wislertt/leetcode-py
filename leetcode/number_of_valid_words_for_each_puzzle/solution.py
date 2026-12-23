from collections import Counter


class Solution:
    # Time: O(W * L + P * 2^6) for W words of length L and P puzzles
    # Space: O(W)
    def find_num_of_valid_words(self, words: list[str], puzzles: list[str]) -> list[int]:
        word_counts = Counter(self._letter_mask(word) for word in words)
        result = []
        for puzzle in puzzles:
            first = self._letter_mask(puzzle[0])
            rest = self._letter_mask(puzzle[1:])
            subset = rest
            total = word_counts[first]
            while subset:
                total += word_counts[first | subset]
                subset = (subset - 1) & rest
            result.append(total)
        return result

    @staticmethod
    def _letter_mask(text: str) -> int:
        mask = 0
        for char in text:
            mask |= 1 << (ord(char) - ord("a"))
        return mask
