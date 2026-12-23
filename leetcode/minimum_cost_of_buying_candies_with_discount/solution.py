class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def minimum_cost(self, cost: list[int]) -> int:
        ordered = sorted(cost, reverse=True)
        return sum(ordered) - sum(ordered[2::3])
