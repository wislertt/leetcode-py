class Solution:
    # Time: O(n + m), m = max(costs)
    # Space: O(m)
    def max_ice_cream(self, costs: list[int], coins: int) -> int:
        counts = [0] * (max(costs) + 1)
        for cost in costs:
            counts[cost] += 1

        bought = 0
        for price in range(1, len(counts)):
            if price > coins:
                break
            take = min(counts[price], coins // price)
            bought += take
            coins -= take * price
        return bought
