class Solution:
    # Time: O(m)
    # Space: O(m)
    def execute_instructions(self, n: int, start_pos: list[int], s: str) -> list[int]:
        start_row, start_col = start_pos
        moves = {"L": (0, -1), "R": (0, 1), "U": (-1, 0), "D": (1, 0)}
        m = len(s)
        row, col = 0, 0
        prefix = [(row, col)]
        for instruction in s:
            d_row, d_col = moves[instruction]
            row, col = row + d_row, col + d_col
            prefix.append((row, col))

        # Earliest later prefix index holding each row or column offset
        first_row: dict[int, int] = {}
        first_col: dict[int, int] = {}
        answer = [0] * m
        for i in range(m - 1, -1, -1):
            next_row, next_col = prefix[i + 1]
            first_row[next_row] = i + 1
            first_col[next_col] = i + 1
            row, col = prefix[i]
            exit_index = min(
                first_row.get(row - start_row - 1, m + 1),
                first_row.get(row + n - start_row, m + 1),
                first_col.get(col - start_col - 1, m + 1),
                first_col.get(col + n - start_col, m + 1),
            )
            answer[i] = exit_index - 1 - i
        return answer
