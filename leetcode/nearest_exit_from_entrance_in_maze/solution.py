from collections import deque


class Solution:
    # Time: O(m * n)
    # Space: O(m * n)
    def nearest_exit(self, maze: list[list[str]], entrance: list[int]) -> int:
        rows, cols = len(maze), len(maze[0])
        start = (entrance[0], entrance[1])
        seen = {start}
        queue = deque([(*start, 0)])

        while queue:
            row, col, steps = queue.popleft()
            for r, c in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
                if not (0 <= r < rows and 0 <= c < cols) or maze[r][c] != "." or (r, c) in seen:
                    continue
                if r in (0, rows - 1) or c in (0, cols - 1):
                    return steps + 1
                seen.add((r, c))
                queue.append((r, c, steps + 1))

        return -1
