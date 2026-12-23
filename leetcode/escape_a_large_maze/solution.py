class Solution:
    # n blocked squares and the grid's edges enclose at most n * (n - 1) / 2 squares
    # Time: O(n^2)
    # Space: O(n^2)
    def is_escape_possible(
        self, blocked: list[list[int]], source: list[int], target: list[int]
    ) -> bool:
        size = 10**6
        limit = len(blocked) * (len(blocked) - 1) // 2
        walls = {(x, y) for x, y in blocked}

        def explore(start: tuple[int, int], goal: tuple[int, int]) -> tuple[bool, bool]:
            """Return whether start reaches goal, and whether start is not enclosed."""
            seen = {start}
            stack = [start]
            while stack:
                x, y = stack.pop()
                for cell in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if cell == goal:
                        return True, True
                    if (
                        0 <= cell[0] < size
                        and 0 <= cell[1] < size
                        and cell not in walls
                        and cell not in seen
                    ):
                        seen.add(cell)
                        stack.append(cell)
                if len(seen) > limit:
                    return False, True
            return False, False

        first = (source[0], source[1])
        last = (target[0], target[1])
        reached, is_free = explore(first, last)
        return reached or (is_free and explore(last, first)[1])
