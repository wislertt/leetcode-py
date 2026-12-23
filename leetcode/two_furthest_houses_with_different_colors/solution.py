class Solution:
    # Time: O(n)
    # Space: O(1)
    def max_distance(self, colors: list[int]) -> int:
        # An optimal pair always includes one of the two end houses
        first, last, end = colors[0], colors[-1], len(colors) - 1
        best = 0
        for i, color in enumerate(colors):
            if color != first:
                best = max(best, i)
            if color != last:
                best = max(best, end - i)
        return best
