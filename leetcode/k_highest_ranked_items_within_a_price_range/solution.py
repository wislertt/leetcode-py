class Solution:
    # Time: O(m * n * log(m * n))
    # Space: O(m * n)
    def highest_ranked_k_items(
        self, grid: list[list[int]], pricing: list[int], start: list[int], k: int
    ) -> list[list[int]]:
        rows, cols = len(grid), len(grid[0])
        low, high = pricing
        level = [(start[0], start[1])]
        seen = set(level)
        result: list[list[int]] = []

        # BFS yields distances in order, so only cells of one level need sorting.
        while level and len(result) < k:
            ranked = sorted((grid[r][c], r, c) for r, c in level if low <= grid[r][c] <= high)
            result.extend([r, c] for _, r, c in ranked[: k - len(result)])

            next_level: list[tuple[int, int]] = []
            for r, c in level:
                for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= x < rows and 0 <= y < cols and grid[x][y] and (x, y) not in seen:
                        seen.add((x, y))
                        next_level.append((x, y))
            level = next_level

        return result
