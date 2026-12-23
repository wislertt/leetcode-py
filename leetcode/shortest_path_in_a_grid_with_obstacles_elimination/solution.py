class Solution:
    # Time: O(m * n * min(k, m + n))
    # Space: O(m * n * min(k, m + n))
    def shortest_path(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        # A monotone path has at most m + n - 3 obstacles, so it is free to take
        if k >= m + n - 3:
            return m + n - 2

        best = [[-1] * n for _ in range(m)]
        best[0][0] = k
        frontier = [(0, 0, k)]
        steps = 0
        while frontier:
            next_frontier: list[tuple[int, int, int]] = []
            for row, col, remaining in frontier:
                if row == m - 1 and col == n - 1:
                    return steps
                for r, c in ((row + 1, col), (row - 1, col), (row, col + 1), (row, col - 1)):
                    if 0 <= r < m and 0 <= c < n:
                        left = remaining - grid[r][c]
                        if left > best[r][c]:
                            best[r][c] = left
                            next_frontier.append((r, c, left))
            frontier = next_frontier
            steps += 1
        return -1
