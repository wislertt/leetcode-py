import heapq
from typing import ClassVar


class GridMaster:
    # Test-harness API: backs the interactive robot queries with the hidden grid
    STEPS: ClassVar[dict[str, tuple[int, int]]] = {
        "U": (-1, 0),
        "D": (1, 0),
        "L": (0, -1),
        "R": (0, 1),
    }

    def __init__(self, grid: list[list[int]], r1: int, c1: int, r2: int, c2: int) -> None:
        self._grid = grid
        self._position = (r1, c1)
        self._target = (r2, c2)

    def can_move(self, direction: str) -> bool:
        r = self._position[0] + self.STEPS[direction][0]
        c = self._position[1] + self.STEPS[direction][1]
        return 0 <= r < len(self._grid) and 0 <= c < len(self._grid[0]) and self._grid[r][c] > 0

    def move(self, direction: str) -> int:
        if not self.can_move(direction):
            return -1
        r = self._position[0] + self.STEPS[direction][0]
        c = self._position[1] + self.STEPS[direction][1]
        self._position = (r, c)
        return self._grid[r][c]

    def is_target(self) -> bool:
        return self._position == self._target


class Solution:
    # Iterative DFS maps the reachable cells, then Dijkstra runs on that map
    # Time: O(mn log(mn))
    # Space: O(mn)
    def find_shortest_path(self, master: GridMaster) -> int:
        steps = (("U", -1, 0, "D"), ("D", 1, 0, "U"), ("L", 0, -1, "R"), ("R", 0, 1, "L"))
        costs: dict[tuple[int, int], int] = {(0, 0): 0}
        target = (0, 0) if master.is_target() else None
        # Each frame: cell, the move that leads back, and the directions left to try
        stack = [((0, 0), "", iter(steps))]
        while stack:
            (r, c), back, remaining = stack[-1]
            for direction, dr, dc, reverse in remaining:
                cell = (r + dr, c + dc)
                if cell in costs or not master.can_move(direction):
                    continue
                costs[cell] = master.move(direction)
                if master.is_target():
                    target = cell
                stack.append((cell, reverse, iter(steps)))
                break
            else:
                stack.pop()
                if back:
                    master.move(back)

        if target is None:
            return -1

        best = {(0, 0): 0}
        heap = [(0, 0, 0)]
        while heap:
            total, r, c = heapq.heappop(heap)
            if (r, c) == target:
                return total
            if total > best[r, c]:
                continue
            for _, dr, dc, _ in steps:
                cell = (r + dr, c + dc)
                if cell in costs and (cell not in best or total + costs[cell] < best[cell]):
                    best[cell] = total + costs[cell]
                    heapq.heappush(heap, (best[cell], *cell))
        return -1
