class Solution:
    # Time: O(n log log n)
    # Space: O(n)
    def num_prime_arrangements(self, n: int) -> int:
        mod = 1_000_000_007
        is_prime = [False, False] + [True] * (n - 1)
        for factor in range(2, int(n**0.5) + 1):
            if is_prime[factor]:
                for multiple in range(factor * factor, n + 1, factor):
                    is_prime[multiple] = False

        prime_count = sum(is_prime)
        result = 1
        for group_size in (prime_count, n - prime_count):
            for choices in range(2, group_size + 1):
                result = result * choices % mod
        return result
