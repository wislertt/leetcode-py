class Solution:
    # Time: O(m * 2^m + m * s^2 + n * s^2), s = 3 * 2^(m - 1) valid columns
    # Space: O(m * s + s^2)
    def color_the_grid(self, m: int, n: int) -> int:
        mod = 1_000_000_007
        columns = [""]
        for _ in range(m):
            columns = [col + c for col in columns for c in "RGB" if not col.endswith(c)]

        compatible = [
            [j for j, other in enumerate(columns) if all(map(str.__ne__, col, other))]
            for col in columns
        ]

        ways = [1] * len(columns)
        for _ in range(n - 1):
            ways = [sum(ways[j] for j in row) % mod for row in compatible]

        return sum(ways) % mod
