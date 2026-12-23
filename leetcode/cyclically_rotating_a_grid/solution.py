class Solution:
    # Time: O(m * n)
    # Space: O(m * n) for the result; O(m + n) extra per layer
    def rotate_grid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        m, n = len(grid), len(grid[0])
        result = [row.copy() for row in grid]

        for layer in range(min(m, n) // 2):
            bottom, right = m - 1 - layer, n - 1 - layer
            # Cells of the ring in clockwise order, so a rotation reads k places ahead.
            cells = [(layer, col) for col in range(layer, right)]
            cells.extend((row, right) for row in range(layer, bottom))
            cells.extend((bottom, col) for col in range(right, layer, -1))
            cells.extend((row, layer) for row in range(bottom, layer, -1))

            values = [grid[row][col] for row, col in cells]
            shift = k % len(values)
            rotated = values[shift:] + values[:shift]
            for (row, col), value in zip(cells, rotated, strict=True):
                result[row][col] = value

        return result
