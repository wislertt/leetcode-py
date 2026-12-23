class Solution:
    # Time: O(log n), where n is prime_factors, for modular exponentiation
    # Space: O(1)
    def max_nice_divisors(self, prime_factors: int) -> int:
        if prime_factors <= 4:
            return prime_factors
        mod = 1_000_000_007
        # The count is the product of the exponents, so split the sum into as many 3s as possible
        threes, rest = divmod(prime_factors, 3)
        if rest == 1:
            threes, rest = threes - 1, 4
        return pow(3, threes, mod) * (rest or 1) % mod
