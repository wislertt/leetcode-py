from itertools import zip_longest


class Solution:
    # Time: O(w * m) for w words with longest length m
    # Space: O(w * m)
    def print_vertically(self, s: str) -> list[str]:
        columns = zip_longest(*s.split(), fillvalue=" ")
        return ["".join(column).rstrip() for column in columns]
