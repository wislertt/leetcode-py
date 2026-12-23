import heapq


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def get_number_of_backlog_orders(self, orders: list[list[int]]) -> int:
        # Heaps hold [key, amount]; buy prices are negated so both heaps are min-heaps.
        buys: list[list[int]] = []
        sells: list[list[int]] = []
        for price, amount, order_type in orders:
            own, other, sign = (sells, buys, 1) if order_type else (buys, sells, -1)
            # One test for both sides: best sell <= buy price, or best buy >= sell price.
            while amount and other and other[0][0] <= -sign * price:
                used = min(amount, other[0][1])
                amount -= used
                other[0][1] -= used
                if not other[0][1]:
                    heapq.heappop(other)
            if amount:
                heapq.heappush(own, [sign * price, amount])
        return sum(left for heap in (buys, sells) for _, left in heap) % 1_000_000_007
