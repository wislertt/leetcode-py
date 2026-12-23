class Solution:
    # Time: O(m * n)
    # Space: O(m + n)
    def place_word_in_crossword(self, board: list[list[str]], word: str) -> bool:
        backward = word[::-1]
        for lines in (board, zip(*board, strict=True)):
            for line in lines:
                for slot in "".join(line).split("#"):
                    if len(slot) != len(word):
                        continue
                    for candidate in (word, backward):
                        if all(c in (" ", w) for c, w in zip(slot, candidate, strict=True)):
                            return True
        return False
