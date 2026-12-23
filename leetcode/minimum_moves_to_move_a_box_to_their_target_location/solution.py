class Solution:
    # Time: O(m * n)
    # Space: O(m * n)
    def min_push_box(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        cells = {grid[r][c]: (r, c) for r in range(rows) for c in range(cols)}
        floor = {(r, c) for r in range(rows) for c in range(cols) if grid[r][c] != "#"}
        adjacent = {
            (r, c): [
                cell for cell in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)) if cell in floor
            ]
            for r, c in floor
        }

        # Tarjan: two neighbors of a box stay connected without its cell
        # exactly when both edges to them are in one biconnected component.
        order: dict[tuple[int, int], int] = {}
        low: dict[tuple[int, int], int] = {}
        block: dict[tuple[tuple[int, int], tuple[int, int]], int] = {}
        edges: list[tuple[tuple[int, int], tuple[int, int]]] = []
        blocks = 0

        def dfs(node: tuple[int, int], parent: tuple[int, int] | None) -> None:
            nonlocal blocks
            order[node] = low[node] = len(order)
            for nxt in adjacent[node]:
                if nxt not in order:
                    edges.append((node, nxt))
                    dfs(nxt, node)
                    low[node] = min(low[node], low[nxt])
                    if low[nxt] >= order[node]:
                        blocks += 1
                        while True:
                            a, b = edges.pop()
                            block[a, b] = block[b, a] = blocks
                            if (a, b) == (node, nxt):
                                break
                elif nxt != parent and order[nxt] < order[node]:
                    edges.append((node, nxt))
                    low[node] = min(low[node], order[nxt])

        for cell in floor:
            if cell not in order:
                dfs(cell, None)

        box, target, player = cells["B"], cells["T"], cells["S"]
        reached = {player}
        stack = [player]
        while stack:
            for nxt in adjacent[stack.pop()]:
                if nxt != box and nxt not in reached:
                    reached.add(nxt)
                    stack.append(nxt)

        # A state is (box, the neighbor of the box where the player stands)
        level = [(box, side) for side in adjacent[box] if side in reached]
        seen = set(level)
        pushes = 0
        while level:
            pushes += 1
            next_level: list[tuple[tuple[int, int], tuple[int, int]]] = []
            for (r, c), (pr, pc) in level:
                new_box = (2 * r - pr, 2 * c - pc)
                if new_box not in floor or (new_box, (r, c)) in seen:
                    continue
                if new_box == target:
                    return pushes
                # Each side is added once, as part of its whole component
                component = block[new_box, (r, c)]
                for side in adjacent[new_box]:
                    if block[new_box, side] == component:
                        seen.add((new_box, side))
                        next_level.append((new_box, side))
            level = next_level
        return -1
