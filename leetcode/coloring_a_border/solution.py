class Solution:
    # Time: O(m*n)
    # Space: O(m*n)
    def color_border(
        self, grid: list[list[int]], row: int, col: int, color: int
    ) -> list[list[int]]:
        m, n = len(grid), len(grid[0])
        original = grid[row][col]
        seen = {(row, col)}
        stack = [(row, col)]
        border: list[tuple[int, int]] = []

        while stack:
            r, c = stack.pop()
            same_neighbors = 0
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == original:
                    same_neighbors += 1
                    if (nr, nc) not in seen:
                        seen.add((nr, nc))
                        stack.append((nr, nc))
            if same_neighbors < 4:
                border.append((r, c))

        for r, c in border:
            grid[r][c] = color
        return grid
