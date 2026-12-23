class Solution:
    # Time: O(n^2)
    # Space: O(n)
    def check_valid(self, matrix: list[list[int]]) -> bool:
        required = set(range(1, len(matrix) + 1))
        return all(set(row) == required for row in matrix) and all(
            set(column) == required for column in zip(*matrix, strict=True)
        )
