class Solution:
    # Time: O(m * n * min(m, n))
    # Space: O(m * n)
    def largest_1_bordered_square(self, grid: list[list[int]]) -> int:
        cols = len(grid[0])
        up = [0] * cols  # run of 1s ending at the current row, per column
        left_rows: list[list[int]] = []
        best = 0

        for r, row in enumerate(grid):
            left = [0] * cols
            run = 0
            for c, value in enumerate(row):
                run = run + 1 if value else 0
                left[c] = run
                up[c] = up[c] + 1 if value else 0
            left_rows.append(left)

            for c in range(cols):
                # (r, c) is the bottom-right corner: only sides longer than best matter
                for side in range(min(left[c], up[c]), best, -1):
                    if up[c - side + 1] >= side and left_rows[r - side + 1][c] >= side:
                        best = side
                        break

        return best * best
