class Solution:
    # Time: O(m * n * alpha(m * n))
    # Space: O(m * n)
    def contains_cycle(self, grid: list[list[str]]) -> bool:
        rows, cols = len(grid), len(grid[0])
        parent = list(range(rows * cols))
        size = [1] * (rows * cols)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> bool:
            root_a, root_b = find(a), find(b)
            if root_a == root_b:
                return False
            if size[root_a] < size[root_b]:
                root_a, root_b = root_b, root_a
            parent[root_b] = root_a
            size[root_a] += size[root_b]
            return True

        for r, row in enumerate(grid):
            for c, value in enumerate(row):
                cell = r * cols + c
                # An edge between cells that are already connected closes a cycle
                if r > 0 and grid[r - 1][c] == value and not union(cell, cell - cols):
                    return True
                if c > 0 and row[c - 1] == value and not union(cell, cell - 1):
                    return True
        return False
