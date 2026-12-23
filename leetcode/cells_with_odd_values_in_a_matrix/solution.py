class Solution:
    # Time: O(m + n + k), k = len(indices)
    # Space: O(m + n)
    def odd_cells(self, m: int, n: int, indices: list[list[int]]) -> int:
        odd_rows = [False] * m
        odd_cols = [False] * n
        for r, c in indices:
            odd_rows[r] = not odd_rows[r]
            odd_cols[c] = not odd_cols[c]
        rows, cols = sum(odd_rows), sum(odd_cols)
        # A cell is odd when exactly one of its row and column is odd
        return rows * (n - cols) + cols * (m - rows)
