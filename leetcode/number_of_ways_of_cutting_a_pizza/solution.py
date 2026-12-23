class Solution:
    # Time: O(k * rows * cols)
    # Space: O(rows * cols)
    def ways(self, pizza: list[str], k: int) -> int:
        mod = 1_000_000_007
        rows, cols = len(pizza), len(pizza[0])

        apples = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r in range(rows - 1, -1, -1):
            in_row = 0
            for c in range(cols - 1, -1, -1):
                in_row += pizza[r][c] == "A"
                apples[r][c] = apples[r + 1][c] + in_row

        counts = [[int(apples[r][c] > 0) for c in range(cols)] for r in range(rows)]
        for _ in range(k - 1):
            below = [[0] * cols for _ in range(rows + 1)]
            right = [[0] * (cols + 1) for _ in range(rows)]
            # First cut position that leaves an apple in the piece given away
            row_cut = [rows] * cols
            col_cut = [cols] * rows
            next_counts = [[0] * cols for _ in range(rows)]

            for r in range(rows - 1, -1, -1):
                for c in range(cols - 1, -1, -1):
                    if apples[r][c] > apples[r + 1][c]:
                        row_cut[c] = r + 1
                    if apples[r][c] > apples[r][c + 1]:
                        col_cut[r] = c + 1
                    next_counts[r][c] = (below[row_cut[c]][c] + right[r][col_cut[r]]) % mod
                    below[r][c] = (below[r + 1][c] + counts[r][c]) % mod
                    right[r][c] = (right[r][c + 1] + counts[r][c]) % mod

            counts = next_counts

        return counts[0][0]
