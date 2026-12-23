from itertools import pairwise


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def max_profit(self, inventory: list[int], orders: int) -> int:
        mod = 1_000_000_007
        levels = [*sorted(inventory, reverse=True), 0]
        total = 0
        for colors, (high, low) in enumerate(pairwise(levels), start=1):
            sold = min(orders, colors * (high - low))
            rows, rest = divmod(sold, colors)
            bottom = high - rows
            total += colors * (high + bottom + 1) * rows // 2 + rest * bottom
            orders -= sold
            if orders == 0:
                break
        return total % mod
