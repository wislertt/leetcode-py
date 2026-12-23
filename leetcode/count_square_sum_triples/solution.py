import math


class Solution:
    # Time: O(n log n)
    # Space: O(1)
    def count_triples(self, n: int) -> int:
        # Euclid's formula: each primitive triple comes from one coprime (m, k) of opposite parity
        count = 0
        for m in range(2, math.isqrt(n - 1) + 1):
            for k in range(1 + m % 2, m, 2):
                c = m * m + k * k
                if c <= n and math.gcd(m, k) == 1:
                    count += 2 * (n // c)
        return count
