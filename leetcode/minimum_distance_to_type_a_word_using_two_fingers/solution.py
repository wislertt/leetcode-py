import itertools


class Solution:
    # Time: O(a * n), a = 26 letters, n = len(word)
    # Space: O(a + n)
    def minimum_distance(self, word: str) -> int:
        def distance(a: int, b: int) -> int:
            row_a, col_a = divmod(a, 6)
            row_b, col_b = divmod(b, 6)
            return abs(row_a - row_b) + abs(col_a - col_b)

        letters = [ord(char) - ord("A") for char in word]
        # saved[c]: most distance saved over one finger while the idle finger rests on c
        saved = [0] * 26
        total = 0
        for prev, curr in itertools.pairwise(letters):
            step = distance(prev, curr)
            total += step
            # Move the idle finger from c to curr, so the other one is left on prev
            saved[prev] = max(
                saved[prev], max(saved[c] + step - distance(c, curr) for c in range(26))
            )
        return total - max(saved)
