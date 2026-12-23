class Solution:
    # n is the side of the board (8), q the number of queens
    # Time: O(q + n)
    # Space: O(q)
    def queens_attack_the_king(self, queens: list[list[int]], king: list[int]) -> list[list[int]]:
        size = 8
        occupied = {(row, col) for row, col in queens}
        attackers: list[list[int]] = []

        for d_row in (-1, 0, 1):
            for d_col in (-1, 0, 1):
                if d_row == d_col == 0:
                    continue
                row, col = king[0] + d_row, king[1] + d_col
                while 0 <= row < size and 0 <= col < size:
                    if (row, col) in occupied:
                        attackers.append([row, col])
                        break
                    row += d_row
                    col += d_col

        return attackers
