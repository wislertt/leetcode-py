from collections import deque


class Solution:
    # Time: O(n^2)
    # Space: O(n^2)
    def minimum_moves(self, grid: list[list[int]]) -> int:
        n = len(grid)
        target = (n - 1, n - 2, False)

        def is_free(r: int, c: int) -> bool:
            return r < n and c < n and grid[r][c] == 0

        start = (0, 0, False)
        seen = {start}
        queue = deque([(start, 0)])
        while queue:
            state, moves = queue.popleft()
            if state == target:
                return moves

            r, c, vertical = state
            below = is_free(r + 1, c) and is_free(r + 1, c + 1)
            beside = is_free(r, c + 1) and is_free(r + 1, c + 1)
            can_right = beside if vertical else is_free(r, c + 2)
            can_down = is_free(r + 2, c) if vertical else below
            can_rotate = beside if vertical else below

            for allowed, following in (
                (can_right, (r, c + 1, vertical)),
                (can_down, (r + 1, c, vertical)),
                (can_rotate, (r, c, not vertical)),
            ):
                if allowed and following not in seen:
                    seen.add(following)
                    queue.append((following, moves + 1))

        return -1
