class Solution:
    # Time: O(log_k(n))
    # Space: O(1)
    def sum_base(self, n: int, k: int) -> int:
        total = 0
        while n:
            n, digit = divmod(n, k)
            total += digit
        return total
