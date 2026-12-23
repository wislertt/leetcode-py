class Solution:
    # Time: O(m log n)
    # Space: O(m)
    def find_peak_grid(self, mat: list[list[int]]) -> list[int]:
        left, right = 0, len(mat[0]) - 1
        while True:
            mid = (left + right) // 2
            column = [line[mid] for line in mat]
            row = column.index(max(column))
            if mid > left and mat[row][mid - 1] > mat[row][mid]:
                right = mid - 1
            elif mid < right and mat[row][mid + 1] > mat[row][mid]:
                left = mid + 1
            else:
                return [row, mid]
