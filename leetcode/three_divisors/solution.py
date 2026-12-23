import math


class Solution:
    # Time: O(n^(1/4))
    # Space: O(1)
    def is_three(self, n: int) -> bool:
        # Exactly three divisors means n is the square of a prime
        root = math.isqrt(n)
        if root < 2 or root * root != n:
            return False
        return all(root % d for d in range(2, math.isqrt(root) + 1))
