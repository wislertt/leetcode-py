import math


class Solution:
    # Time: O(q * sqrt(k))
    # Space: O(q) for the answer
    def ways_to_fill_array(self, queries: list[list[int]]) -> list[int]:
        mod = 1_000_000_007
        answer: list[int] = []
        for n, k in queries:
            ways = 1
            factor = 2
            while factor * factor <= k:
                exponent = 0
                while k % factor == 0:
                    k //= factor
                    exponent += 1
                # Stars and bars: spread this prime's exponent over n slots
                ways = ways * math.comb(n + exponent - 1, exponent) % mod
                factor += 1
            # A prime left above sqrt(k) has exponent 1, so it has n places to go
            answer.append(ways * n % mod if k > 1 else ways)
        return answer
