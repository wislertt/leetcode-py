class Solution:
    # Time: O(1)
    # Space: O(1)
    def num_moves_stones(self, a: int, b: int, c: int) -> list[int]:
        x, y, z = sorted((a, b, c))
        max_moves = z - x - 2
        if max_moves == 0:
            return [0, 0]

        # A gap of at most one free cell lets the far stone finish in a single move
        min_moves = 1 if min(y - x, z - y) <= 2 else 2
        return [min_moves, max_moves]
