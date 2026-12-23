class Solution:
    # Time: O(m * n)
    # Space: O(m + n)
    def num_special(self, mat: list[list[int]]) -> int:
        row_sums = [sum(row) for row in mat]
        col_sums = [sum(col) for col in zip(*mat, strict=True)]
        return sum(
            value == 1 and row_sums[i] == 1 and col_sums[j] == 1
            for i, row in enumerate(mat)
            for j, value in enumerate(row)
        )
