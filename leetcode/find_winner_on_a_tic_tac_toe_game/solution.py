class Solution:
    # Time: O(m) for m moves
    # Space: O(1), eight line counters
    def tictactoe(self, moves: list[list[int]]) -> str:
        rows, cols = [0] * 3, [0] * 3
        diagonal = anti_diagonal = 0
        for turn, (row, col) in enumerate(moves):
            # A adds 1 and B subtracts 1, so only one player can reach a total of 3.
            step = 1 if turn % 2 == 0 else -1
            rows[row] += step
            cols[col] += step
            if row == col:
                diagonal += step
            if row + col == 2:
                anti_diagonal += step
            if 3 in map(abs, (rows[row], cols[col], diagonal, anti_diagonal)):
                return "A" if step == 1 else "B"
        return "Draw" if len(moves) == 9 else "Pending"
