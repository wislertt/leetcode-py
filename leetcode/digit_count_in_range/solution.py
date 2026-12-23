class Solution:
    # Time: O(log10(high))
    # Space: O(1)
    def digits_count(self, d: int, low: int, high: int) -> int:
        return self._count_up_to(d, high) - self._count_up_to(d, low - 1)

    def _count_up_to(self, d: int, n: int) -> int:
        total = 0
        place = 1
        while place <= n:
            prefix, rest = divmod(n, place * 10)
            total += prefix * place + min(max(rest - d * place + 1, 0), place)
            if d == 0:
                # A zero under an empty prefix is a leading zero
                total -= place
            place *= 10
        return total
