class Solution:
    # Time: O(n^3 + n * 2^n)
    # Space: O(n^2 + 2^n)
    def minimum_lines(self, points: list[list[int]]) -> int:
        n = len(points)
        # line[i][j] is the bitmask of all points on the line through points i and j
        line = [[0] * n for _ in range(n)]
        for i, (x1, y1) in enumerate(points):
            for j, (x2, y2) in enumerate(points):
                for k, (x3, y3) in enumerate(points):
                    if (x2 - x1) * (y3 - y1) == (x3 - x1) * (y2 - y1):
                        line[i][j] |= 1 << k

        # best[mask] is the fewest lines that cover the points in mask
        best = [0] * (1 << n)
        for mask in range(1, 1 << n):
            i = (mask & -mask).bit_length() - 1
            fewest = best[mask & (mask - 1)] + 1
            for j in range(i + 1, n):
                if mask >> j & 1:
                    fewest = min(fewest, best[mask & ~line[i][j]] + 1)
            best[mask] = fewest
        return best[-1]
