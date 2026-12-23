class Solution:
    # Time: O(n^2)
    # Space: O(1)
    def find_rotation(self, mat: list[list[int]], target: list[list[int]]) -> bool:
        n = len(mat)
        same = quarter = half = three_quarters = True
        for i in range(n):
            for j in range(n):
                value = target[i][j]
                same = same and value == mat[i][j]
                quarter = quarter and value == mat[n - 1 - j][i]
                half = half and value == mat[n - 1 - i][n - 1 - j]
                three_quarters = three_quarters and value == mat[j][n - 1 - i]
        return same or quarter or half or three_quarters
