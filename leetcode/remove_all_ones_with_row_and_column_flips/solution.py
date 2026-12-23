class Solution:
    # Time: O(m * n)
    # Space: O(n)
    def remove_ones(self, grid: list[list[int]]) -> bool:
        first = grid[0]
        flipped = [1 - cell for cell in first]
        return all(row in (first, flipped) for row in grid)
