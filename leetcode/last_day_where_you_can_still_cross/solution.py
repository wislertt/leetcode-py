class Solution:
    # Time: O(m * n * alpha(m * n)) for m rows and n columns
    # Space: O(m * n)
    def latest_day_to_cross(self, row: int, col: int, cells: list[list[int]]) -> int:
        top = row * col
        bottom = top + 1
        parent = list(range(top + 2))
        size = [1] * (top + 2)
        land = [False] * top

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            a, b = find(a), find(b)
            if a == b:
                return
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]

        # Drain the water from the last day back until top and bottom connect.
        for day in range(len(cells) - 1, -1, -1):
            r, c = cells[day][0] - 1, cells[day][1] - 1
            cell = r * col + c
            land[cell] = True
            if r == 0:
                union(cell, top)
            if r == row - 1:
                union(cell, bottom)
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < row and 0 <= nc < col and land[nr * col + nc]:
                    union(cell, nr * col + nc)
            if find(top) == find(bottom):
                return day
        return 0
