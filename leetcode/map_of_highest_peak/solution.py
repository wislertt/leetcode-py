from collections import deque


class Solution:
    # Time: O(m * n)
    # Space: O(m * n)
    def highest_peak(self, is_water: list[list[int]]) -> list[list[int]]:
        # Multi-source BFS from all water cells
        rows, cols = len(is_water), len(is_water[0])
        height = [[0 if cell else -1 for cell in row] for row in is_water]
        queue = deque((i, j) for i in range(rows) for j in range(cols) if is_water[i][j])
        while queue:
            i, j = queue.popleft()
            for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if 0 <= x < rows and 0 <= y < cols and height[x][y] < 0:
                    height[x][y] = height[i][j] + 1
                    queue.append((x, y))
        return height
