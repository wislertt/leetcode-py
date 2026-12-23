class Solution:
    # Time: O(total / max(cost1, cost2) + 1)
    # Space: O(1)
    def ways_to_buy_pens_pencils(self, total: int, cost1: int, cost2: int) -> int:
        # Enumerate the dearer item, which has the fewest possible counts
        low, high = sorted((cost1, cost2))
        return sum((total - spent) // low + 1 for spent in range(0, total + 1, high))
