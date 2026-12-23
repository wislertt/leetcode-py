import math
from collections import Counter
from itertools import combinations_with_replacement


class Solution:
    # Time: O(n * log(k) + d^2), d = distinct gcd(x, k) values, at most min(n, divisors of k)
    # Space: O(d)
    def count_pairs(self, nums: list[int], k: int) -> int:
        counts = Counter(math.gcd(num, k) for num in nums)
        pairs = 0
        for (a, count_a), (b, count_b) in combinations_with_replacement(counts.items(), 2):
            if a * b % k == 0:
                pairs += count_a * (count_a - 1) // 2 if a == b else count_a * count_b
        return pairs
