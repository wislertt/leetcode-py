from collections import Counter, defaultdict
from math import gcd


class Solution:
    # Time: O(n * (log k + d)), d = number of divisors of k
    # Space: O(n)
    def count_pairs(self, nums: list[int], k: int) -> int:
        # i * j is divisible by k exactly when gcd(i, k) * gcd(j, k) is
        seen: defaultdict[int, Counter[int]] = defaultdict(Counter)
        pairs = 0
        for index, num in enumerate(nums):
            divisor = gcd(index, k)
            pairs += sum(count for other, count in seen[num].items() if other * divisor % k == 0)
            seen[num][divisor] += 1
        return pairs
