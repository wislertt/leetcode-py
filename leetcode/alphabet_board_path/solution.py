class Solution:
    # Time: O(n)
    # Space: O(n)
    def alphabet_board_path(self, target: str) -> str:
        row, col = 0, 0
        path: list[str] = []
        for char in target:
            next_row, next_col = divmod(ord(char) - ord("a"), 5)
            # "z" is alone in its row: go up or left before down or right to stay on the board
            path += [
                "U" * (row - next_row),
                "L" * (col - next_col),
                "D" * (next_row - row),
                "R" * (next_col - col),
                "!",
            ]
            row, col = next_row, next_col
        return "".join(path)
