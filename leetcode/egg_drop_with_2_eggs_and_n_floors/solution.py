from math import isqrt


class Solution:
    # Time: O(1) for the bounded n
    # Space: O(1)
    def two_egg_drop(self, n: int) -> int:
        # k moves cover k * (k + 1) / 2 floors, so take the smallest k that reaches n
        return (isqrt(8 * n - 7) + 1) // 2
