from math import gcd


class Solution:
    # Time: O(n^2 * log n)
    # Space: O(n^2)
    def simplified_fractions(self, n: int) -> list[str]:
        return [
            f"{numerator}/{denominator}"
            for denominator in range(2, n + 1)
            for numerator in range(1, denominator)
            if gcd(numerator, denominator) == 1
        ]
