from collections import Counter
from itertools import combinations_with_replacement
from math import comb, prod


class Solution:
    # Time: O(n + m^3), n = len(nums), m = distinct values (at most 100)
    # Space: O(m)
    def single_divisor_triplet(self, nums: list[int]) -> int:
        counts = Counter(nums)
        result = 0
        for triplet in combinations_with_replacement(counts, 3):
            total = sum(triplet)
            if sum(total % value == 0 for value in triplet) != 1:
                continue
            index_sets = prod(comb(counts[v], k) for v, k in Counter(triplet).items())
            # Every set of three indices can be ordered in 3! ways
            result += 6 * index_sets
        return result
