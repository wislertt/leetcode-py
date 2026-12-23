import itertools


class Solution:
    # Time: O(m * n * min(m, n)^2)
    # Space: O(m * n)
    def largest_magic_square(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        rows = [list(itertools.accumulate(row, initial=0)) for row in grid]
        cols = [list(itertools.accumulate(col, initial=0)) for col in zip(*grid, strict=True)]
        diag = [[0] * (n + 1) for _ in range(m + 1)]
        anti = [[0] * (n + 1) for _ in range(m + 1)]
        for r, row in enumerate(grid):
            for c, value in enumerate(row):
                diag[r + 1][c + 1] = diag[r][c] + value
                anti[r + 1][c] = anti[r][c + 1] + value

        def is_magic(r: int, c: int, k: int) -> bool:
            target = diag[r + k][c + k] - diag[r][c]
            if anti[r + k][c] - anti[r][c + k] != target:
                return False
            if any(rows[i][c + k] - rows[i][c] != target for i in range(r, r + k)):
                return False
            return all(cols[j][r + k] - cols[j][r] == target for j in range(c, c + k))

        for k in range(min(m, n), 1, -1):
            for r in range(m - k + 1):
                for c in range(n - k + 1):
                    if is_magic(r, c, k):
                        return k
        return 1
