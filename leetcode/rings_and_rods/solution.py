class Solution:
    # Time: O(n)
    # Space: O(1), at most 10 rods with 3 colors each
    def count_points(self, rings: str) -> int:
        rods: dict[str, set[str]] = {}
        for i in range(0, len(rings), 2):
            rods.setdefault(rings[i + 1], set()).add(rings[i])
        return sum(len(colors) == 3 for colors in rods.values())
