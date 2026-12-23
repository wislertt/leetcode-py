from collections import deque


class Solution:
    # Time: O(2^(m*n) * m*n)
    # Space: O(2^(m*n) + m*n)
    def min_flips(self, mat: list[list[int]]) -> int:
        rows, cols = len(mat), len(mat[0])
        start = 0
        flips: list[int] = []
        for r in range(rows):
            for c in range(cols):
                start |= mat[r][c] << (r * cols + c)
                mask = 0
                for i, j in ((r, c), (r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= i < rows and 0 <= j < cols:
                        mask |= 1 << (i * cols + j)
                flips.append(mask)

        # BFS over matrix states, each packed into one bitmask
        steps = {start: 0}
        queue = deque([start])
        while queue:
            state = queue.popleft()
            if state == 0:
                return steps[state]
            for mask in flips:
                nxt = state ^ mask
                if nxt not in steps:
                    steps[nxt] = steps[state] + 1
                    queue.append(nxt)
        return -1
