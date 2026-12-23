class Solution:
    # Time: O(n^2)
    # Space: O(n)
    def min_swaps(self, grid: list[list[int]]) -> int:
        n = len(grid)
        zeros = [next((k for k, cell in enumerate(reversed(row)) if cell), n) for row in grid]
        swaps = 0
        for i in range(n):
            need = n - 1 - i
            j = next((k for k, count in enumerate(zeros) if count >= need), -1)
            if j == -1:
                return -1
            swaps += j
            zeros.pop(j)
        return swaps
