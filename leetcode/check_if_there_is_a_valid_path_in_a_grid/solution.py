class Solution:
    # (row step, column step) of the two openings of each street type
    OPENINGS: tuple[tuple[tuple[int, int], tuple[int, int]], ...] = (
        ((0, -1), (0, 1)),
        ((-1, 0), (1, 0)),
        ((0, -1), (1, 0)),
        ((0, 1), (1, 0)),
        ((0, -1), (-1, 0)),
        ((0, 1), (-1, 0)),
    )

    # Time: O(m * n)
    # Space: O(m * n)
    def has_valid_path(self, grid: list[list[int]]) -> bool:
        m, n = len(grid), len(grid[0])
        seen = {(0, 0)}
        stack = [(0, 0)]
        while stack:
            row, col = stack.pop()
            for dr, dc in self.OPENINGS[grid[row][col] - 1]:
                r, c = row + dr, col + dc
                # The neighbor must open back toward this cell
                if (
                    0 <= r < m
                    and 0 <= c < n
                    and (r, c) not in seen
                    and (-dr, -dc) in self.OPENINGS[grid[r][c] - 1]
                ):
                    seen.add((r, c))
                    stack.append((r, c))
        return (m - 1, n - 1) in seen
