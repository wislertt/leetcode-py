class Solution:
    # Time: O(h * (h+1)^w * w^2), h = max(n, m), w = min(n, m), far less with pruning
    # Space: O((h+1)^w * w) for the memoized column profiles
    def tiling_rectangle(self, n: int, m: int) -> int:
        width, height = sorted((n, m))
        best = height  # greedy (Euclidean) cutting never needs more squares than this
        fewest: dict[tuple[int, ...], int] = {}

        def backtrack(heights: tuple[int, ...], used: int) -> None:
            nonlocal best
            low = min(heights)
            if low == height:
                best = min(best, used)
                return
            if used + 1 >= best or fewest.get(heights, best) <= used:
                return
            fewest[heights] = used

            # Fill the lowest, leftmost gap with every square that fits, largest first
            left = heights.index(low)
            side = 1
            limit = min(width - left, height - low)
            while side < limit and heights[left + side] == low:
                side += 1
            for size in range(side, 0, -1):
                filled = heights[:left] + (low + size,) * size + heights[left + size :]
                backtrack(filled, used + 1)

        backtrack((0,) * width, 0)
        return best
