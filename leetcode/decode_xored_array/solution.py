import itertools
import operator


class Solution:
    # Time: O(n)
    # Space: O(n) for the returned array
    def decode(self, encoded: list[int], first: int) -> list[int]:
        return list(itertools.accumulate(encoded, operator.xor, initial=first))
