from collections.abc import Iterator


class Solution:
    # Time: O((m * n)^1.5), Hopcroft-Karp on at most m * n cells and 2 * m * n edges
    # Space: O(m * n)
    def minimum_operations(self, grid: list[list[int]]) -> int:
        # The fewest flips is a minimum vertex cover, which equals a maximum matching here
        rows, cols = len(grid), len(grid[0])
        graph: dict[int, list[int]] = {}
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] and (r + c) % 2 == 0:
                    near = ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1))
                    graph[r * cols + c] = [
                        x * cols + y
                        for x, y in near
                        if 0 <= x < rows and 0 <= y < cols and grid[x][y]
                    ]

        match: dict[int, int] = {}  # odd cell -> even cell
        free: list[int] = []
        for u, neighbors in graph.items():
            v = next((v for v in neighbors if v not in match), None)
            if v is None:
                free.append(u)
            else:
                match[v] = u

        while True:
            level = self._layers(graph, match, free)
            if level is None:
                return len(match)
            edges = {u: iter(graph[u]) for u in level}
            free = [u for u in free if not self._augment(u, level, edges, match)]

    def _layers(
        self, graph: dict[int, list[int]], match: dict[int, int], free: list[int]
    ) -> dict[int, int] | None:
        level = dict.fromkeys(free, 0)
        queue = list(free)
        found = False
        for u in queue:
            for v in graph[u]:
                if v not in match:
                    found = True
                elif match[v] not in level:
                    level[match[v]] = level[u] + 1
                    queue.append(match[v])
        return level if found else None

    def _augment(
        self,
        root: int,
        level: dict[int, int],
        edges: dict[int, Iterator[int]],
        match: dict[int, int],
    ) -> bool:
        # Iterative DFS, because an augmenting path can be longer than the recursion limit
        stack = [root]
        path: list[int] = []
        while stack:
            u = stack[-1]
            for v in edges[u]:
                if v not in match:
                    path.append(v)
                    match.update(zip(path, stack, strict=True))
                    return True
                if level.get(match[v]) == level[u] + 1:
                    path.append(v)
                    stack.append(match[v])
                    break
            else:
                del level[u]
                stack.pop()
                if path:
                    path.pop()
        return False
