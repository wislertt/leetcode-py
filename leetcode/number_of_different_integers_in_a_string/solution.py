import re


class Solution:
    # Time: O(n)
    # Space: O(n)
    def num_different_integers(self, word: str) -> int:
        return len({digits.lstrip("0") for digits in re.findall(r"[0-9]+", word)})
