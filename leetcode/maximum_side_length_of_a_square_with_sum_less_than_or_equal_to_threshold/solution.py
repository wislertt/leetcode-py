class Solution:
    # Time: O(m * n)
    # Space: O(m * n)
    def max_side_length(self, mat: list[list[int]], threshold: int) -> int:
        prefix = [[0] * (len(mat[0]) + 1)]
        best = 0
        for i, row in enumerate(mat, 1):
            prefix.append([0])
            row_sum = 0
            for j, value in enumerate(row, 1):
                row_sum += value
                prefix[i].append(prefix[i - 1][j] + row_sum)
                # Only a square one larger than the best so far can improve the answer
                side = best + 1
                if side <= min(i, j):
                    total = (
                        prefix[i][j]
                        - prefix[i - side][j]
                        - prefix[i][j - side]
                        + prefix[i - side][j - side]
                    )
                    if total <= threshold:
                        best = side
        return best
