class Solution:
    # An odd n has only odd divisors, so its player must hand over an even number.
    # Time: O(1)
    # Space: O(1)
    def divisor_game(self, n: int) -> bool:
        return n % 2 == 0
