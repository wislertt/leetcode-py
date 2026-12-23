from typing import ClassVar


class GridMaster:
    # Test-harness API: backs the interactive can_move/move/is_target interface with the grid
    STEPS: ClassVar[dict[str, tuple[int, int]]] = {
        "U": (-1, 0),
        "D": (1, 0),
        "L": (0, -1),
        "R": (0, 1),
    }

    def __init__(self, grid: list[list[int]]) -> None:
        self.grid = grid
        self.row, self.col = next(
            (row, col)
            for row, values in enumerate(grid)
            for col, value in enumerate(values)
            if value == -1
        )

    def can_move(self, direction: str) -> bool:
        dr, dc = self.STEPS[direction]
        row, col = self.row + dr, self.col + dc
        inside = 0 <= row < len(self.grid) and 0 <= col < len(self.grid[0])
        return inside and self.grid[row][col] != 0

    def move(self, direction: str) -> None:
        if self.can_move(direction):
            dr, dc = self.STEPS[direction]
            self.row, self.col = self.row + dr, self.col + dc

    def is_target(self) -> bool:
        return self.grid[self.row][self.col] == 2


class Solution:
    # Time: O(mn) - iterative DFS maps the reachable cells, then BFS over them
    # Space: O(mn)
    def find_shortest_path(self, master: GridMaster) -> int:
        moves = (("U", "D", -1, 0), ("D", "U", 1, 0), ("L", "R", 0, -1), ("R", "L", 0, 1))
        cells = {(0, 0)}
        target: tuple[int, int] | None = None
        # An explicit stack, because a path can be far longer than the recursion limit
        stack = [(0, 0, "", iter(moves))]
        while stack:
            row, col, back, pending = stack[-1]
            for direction, opposite, dr, dc in pending:
                cell = (row + dr, col + dc)
                if cell in cells or not master.can_move(direction):
                    continue
                cells.add(cell)
                master.move(direction)
                if master.is_target():
                    target = cell
                stack.append((*cell, opposite, iter(moves)))
                break
            else:
                stack.pop()
                if back:
                    master.move(back)

        cells.remove((0, 0))
        frontier = [(0, 0)]
        distance = 0
        while frontier:
            distance += 1
            following: list[tuple[int, int]] = []
            for row, col in frontier:
                for _, _, dr, dc in moves:
                    cell = (row + dr, col + dc)
                    if cell == target:
                        return distance
                    if cell in cells:
                        cells.remove(cell)
                        following.append(cell)
            frontier = following
        return -1
