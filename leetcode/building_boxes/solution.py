from math import isqrt


class Solution:
    # Time: O(n^(1/3))
    # Space: O(1)
    def minimum_boxes(self, n: int) -> int:
        # Largest corner pyramid with side k that uses at most n boxes
        side = 0
        total = 0
        while total + (side + 1) * (side + 2) // 2 <= n:
            side += 1
            total += side * (side + 1) // 2

        # Smallest extra floor count j with j * (j + 1) / 2 >= remaining boxes
        extra = (isqrt(8 * (n - total)) + 1) // 2
        return side * (side + 1) // 2 + extra
