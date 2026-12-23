from collections import defaultdict


class Solution:
    # Time: O(n * m + q * m + p * m * log p), q matching pairs (up to n^2), p distinct puzzles
    # Space: O((n + p) * m), n phrases of length m
    def before_and_after_puzzles(self, phrases: list[str]) -> list[str]:
        by_first_word: defaultdict[str, list[int]] = defaultdict(list)
        for i, phrase in enumerate(phrases):
            by_first_word[phrase.split(" ", 1)[0]].append(i)

        puzzles: set[str] = set()
        for i, phrase in enumerate(phrases):
            last_word = phrase.rsplit(" ", 1)[-1]
            for j in by_first_word.get(last_word, []):
                if i != j:
                    puzzles.add(phrase + phrases[j][len(last_word) :])
        return sorted(puzzles)
