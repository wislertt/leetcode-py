class Solution:
    # Time: O(m * n * log(min(m, n)) + m + n)
    # Space: O(min(m, n)) extra, sorted in place
    def diagonal_sort(self, mat: list[list[int]]) -> list[list[int]]:
        m, n = len(mat), len(mat[0])
        for offset in range(1 - m, n):
            rows = range(max(0, -offset), min(m, n - offset))
            values = sorted(mat[i][i + offset] for i in rows)
            for i, value in zip(rows, values, strict=True):
                mat[i][i + offset] = value
        return mat
