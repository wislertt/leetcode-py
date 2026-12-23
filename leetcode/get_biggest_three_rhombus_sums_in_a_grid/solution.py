class Solution:
    # Time: O(m * n * min(m, n))
    # Space: O(m * n)
    def get_biggest_three(self, grid: list[list[int]]) -> list[int]:
        rows, cols = len(grid), len(grid[0])
        # down_right[r + 1][c + 1] and down_left[r + 1][c] are diagonal sums ending at (r, c)
        down_right = [[0] * (cols + 1) for _ in range(rows + 1)]
        down_left = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r, row in enumerate(grid):
            for c, value in enumerate(row):
                down_right[r + 1][c + 1] = down_right[r][c] + value
                down_left[r + 1][c] = down_left[r][c + 1] + value

        best: set[int] = set()

        def keep(total: int) -> None:
            best.add(total)
            if len(best) > 3:
                best.remove(min(best))

        for r, row in enumerate(grid):
            for c, top in enumerate(row):
                keep(top)
                for k in range(1, min((rows - 1 - r) // 2, c, cols - 1 - c) + 1):
                    # Four inclusive edges count each of the four corners twice
                    edges = (
                        down_right[r + k + 1][c + k + 1]
                        - down_right[r][c]
                        + down_right[r + 2 * k + 1][c + 1]
                        - down_right[r + k][c - k]
                        + down_left[r + k + 1][c - k]
                        - down_left[r][c + 1]
                        + down_left[r + 2 * k + 1][c]
                        - down_left[r + k][c + k + 1]
                    )
                    corners = top + grid[r + k][c - k] + grid[r + k][c + k] + grid[r + 2 * k][c]
                    keep(edges - corners)

        return sorted(best, reverse=True)
