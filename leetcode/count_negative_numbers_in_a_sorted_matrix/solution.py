class Solution:
    # Time: O(m + n)
    # Space: O(1)
    def count_negatives(self, grid: list[list[int]]) -> int:
        # Staircase walk from the top right: the first negative column only moves left
        first_negative = len(grid[0])
        total = 0
        for row in grid:
            while first_negative > 0 and row[first_negative - 1] < 0:
                first_negative -= 1
            total += len(row) - first_negative
        return total
