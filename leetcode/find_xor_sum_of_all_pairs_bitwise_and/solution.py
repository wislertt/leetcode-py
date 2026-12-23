from functools import reduce
from operator import xor


class Solution:
    # Time: O(n + m)
    # Space: O(1)
    def get_xor_sum(self, arr1: list[int], arr2: list[int]) -> int:
        # AND distributes over XOR, so the pairwise sum factors into two XOR folds
        return reduce(xor, arr1) & reduce(xor, arr2)
