class Solution:
    # Time: O(n)
    # Space: O(1)
    def minimum_health(self, damage: list[int], armor: int) -> int:
        return sum(damage) - min(max(damage), armor) + 1
