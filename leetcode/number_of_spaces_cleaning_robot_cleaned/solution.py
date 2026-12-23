class Solution:
    # Time: O(m * n)
    # Space: O(m * n)
    def number_of_clean_rooms(self, room: list[list[int]]) -> int:
        rows, cols = len(room), len(room[0])
        directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
        row = col = facing = 0
        states: set[tuple[int, int, int]] = set()
        cleaned: set[tuple[int, int]] = set()
        # A repeated (cell, facing) state means the robot is looping
        while (row, col, facing) not in states:
            states.add((row, col, facing))
            cleaned.add((row, col))
            next_row = row + directions[facing][0]
            next_col = col + directions[facing][1]
            if 0 <= next_row < rows and 0 <= next_col < cols and room[next_row][next_col] == 0:
                row, col = next_row, next_col
            else:
                facing = (facing + 1) % 4
        return len(cleaned)
