class Solution:
    # Time: O(log n)
    # Space: O(1)
    def count_good_numbers(self, n: int) -> int:
        mod = 1_000_000_007
        return pow(5, (n + 1) // 2, mod) * pow(4, n // 2, mod) % mod
