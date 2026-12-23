class Solution:
    # Time: O(k + log(mod))
    # Space: O(1)
    def number_of_sets(self, n: int, k: int) -> int:
        mod = 1_000_000_007
        # Shared endpoints become strict by adding k - 1 points: choose 2k of n + k - 1
        numerator = 1
        denominator = 1
        for i in range(2 * k):
            numerator = numerator * (n + k - 1 - i) % mod
            denominator = denominator * (i + 1) % mod
        return numerator * pow(denominator, -1, mod) % mod
