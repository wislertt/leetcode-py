from math import isqrt


class Solution:
    # Time: O(sqrt(num))
    # Space: O(1)
    def closest_divisors(self, num: int) -> list[int]:
        # the first divisor found walking down from the square root gives the closest pair
        for factor in range(isqrt(num + 2), 0, -1):
            for product in (num + 1, num + 2):
                if product % factor == 0:
                    return [factor, product // factor]
        raise ValueError("num must be positive")
