class Solution:
    # Time: O(m * n * 2^(m * n))
    # Space: O(2^(m * n))
    def remove_ones(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        row_masks = [((1 << cols) - 1) << (r * cols) for r in range(rows)]
        column = sum(1 << (r * cols) for r in range(rows))
        flips = [
            (1 << (r * cols + c), ~(row_masks[r] | (column << c)))
            for r in range(rows)
            for c in range(cols)
        ]
        start = sum(1 << (r * cols + c) for r in range(rows) for c in range(cols) if grid[r][c])

        seen = {start}
        frontier = [start]
        operations = 0
        while 0 not in seen:
            operations += 1
            next_frontier: list[int] = []
            for state in frontier:
                for bit, keep in flips:
                    if state & bit and (after := state & keep) not in seen:
                        seen.add(after)
                        next_frontier.append(after)
            frontier = next_frontier
        return operations
