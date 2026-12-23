class Solution:
    # Time: O(n + q)
    # Space: O(n)
    def shortest_distance_color(self, colors: list[int], queries: list[list[int]]) -> list[int]:
        n = len(colors)
        # n is larger than any real distance, so it marks a color not seen yet
        nearest = [[n] * n for _ in range(3)]
        for color, distances in enumerate(nearest, 1):
            gap = n
            for i in range(n):
                gap = 0 if colors[i] == color else min(gap + 1, n)
                distances[i] = gap
            gap = n
            for i in range(n - 1, -1, -1):
                gap = 0 if colors[i] == color else min(gap + 1, n)
                distances[i] = min(distances[i], gap)
        return [-1 if nearest[c - 1][i] == n else nearest[c - 1][i] for i, c in queries]
