class Solution:
    # Time: O(m * n)
    # Space: O(m * n)
    def possible_to_stamp(self, grid: list[list[int]], stamp_height: int, stamp_width: int) -> bool:
        m, n = len(grid), len(grid[0])
        occupied = self._prefix_sum(grid)

        # fits[r][c] is 1 when a stamp with its top-left corner at (r, c) covers no occupied cell
        fits = [[0] * n for _ in range(m)]
        for r in range(m - stamp_height + 1):
            top, bottom = occupied[r], occupied[r + stamp_height]
            for c in range(n - stamp_width + 1):
                right = c + stamp_width
                if bottom[right] - bottom[c] - top[right] + top[c] == 0:
                    fits[r][c] = 1
        stamps = self._prefix_sum(fits)

        # An empty cell needs a stamp whose corner is at most one stamp above and left of it
        for r in range(m):
            top, bottom = stamps[max(0, r - stamp_height + 1)], stamps[r + 1]
            for c in range(n):
                if grid[r][c]:
                    continue
                left = max(0, c - stamp_width + 1)
                if bottom[c + 1] - bottom[left] - top[c + 1] + top[left] == 0:
                    return False
        return True

    def _prefix_sum(self, matrix: list[list[int]]) -> list[list[int]]:
        prefix = [[0] * (len(matrix[0]) + 1)]
        for row in matrix:
            running = 0
            current = [0]
            for value, above in zip(row, prefix[-1][1:], strict=True):
                running += value
                current.append(running + above)
            prefix.append(current)
        return prefix
