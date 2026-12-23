class Solution:
    # Time: O(p), the exponent 2^(p-1) - 1 has p - 1 bits
    # Space: O(1)
    def min_non_zero_product(self, p: int) -> int:
        mod = 1_000_000_007
        largest = (1 << p) - 1
        # Keep the largest number and pair the rest into (1, largest - 1)
        pairs = largest >> 1
        return largest % mod * pow(largest - 1, pairs, mod) % mod
