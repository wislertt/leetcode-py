class Solution:
    # Time: O(m * n)
    # Space: O(n)
    def count_pyramids(self, grid: list[list[int]]) -> int:
        width = len(grid[0])
        total = 0
        # Bottom-up finds the pyramids, top-down finds the inverse ones
        for rows in (reversed(grid), iter(grid)):
            below = [0] * width
            for row in rows:
                current = list(row)
                for c in range(1, width - 1):
                    if row[c]:
                        current[c] = min(below[c - 1], below[c], below[c + 1]) + 1
                total += sum(height - 1 for height in current if height)
                below = current
        return total
