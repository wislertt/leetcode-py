class Solution:
    # Time: O(m * n)
    # Space: O(n)
    def max_product_path(self, grid: list[list[int]]) -> int:
        mod = 1_000_000_007
        # (lowest, highest) product per column; only the extremes can become the new extremes
        row_above: list[tuple[int, int]] = []
        for r, row in enumerate(grid):
            current: list[tuple[int, int]] = []
            for c, value in enumerate(row):
                previous: list[int] = []
                if r:
                    previous.extend(row_above[c])
                if c:
                    previous.extend(current[c - 1])
                products = [p * value for p in previous or [1]]
                current.append((min(products), max(products)))
            row_above = current
        best = row_above[-1][1]
        return best % mod if best >= 0 else -1
