class Solution:
    # n = rows * cols, d = moves from one cell <= 1 + min(4 * max jump, rows + cols - 2)
    # Time: O(n^2 * d)
    # Space: O(n^2)
    def can_mouse_win(self, grid: list[str], cat_jump: int, mouse_jump: int) -> bool:
        rows, cols = len(grid), len(grid[0])
        flat = "".join(grid)
        mouse, cat, food = flat.index("M"), flat.index("C"), flat.index("F")

        def moves(cell: int, jump: int) -> list[int]:
            row, col = divmod(cell, cols)
            reach = [cell]
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                for step in range(1, jump + 1):
                    r, c = row + dr * step, col + dc * step
                    if not (0 <= r < rows and 0 <= c < cols) or grid[r][c] == "#":
                        break
                    reach.append(r * cols + c)
            return reach

        open_cells = [i for i, ch in enumerate(flat) if ch != "#"]
        mouse_moves = {i: moves(i, mouse_jump) for i in open_cells}
        cat_moves = {i: moves(i, cat_jump) for i in open_cells}

        # Retrograde analysis: collect the states the mouse can force a win from.
        # A state is (mouse, cat, turn), turn 0 for the mouse; all other states are cat wins.
        # Assumes no forced win on a grid this small is longer than the 1000-turn limit.
        won = {(food, c, turn) for c in open_cells if c != food for turn in (0, 1)}
        cat_options_left = {(m, c): len(cat_moves[c]) for m in open_cells for c in open_cells}
        queue = list(won)

        # The list grows while it is read, which makes it a first in, first out queue
        for m, c, turn in queue:
            # Moves are reversible, so a cell's moves are also the cells that lead to it
            if turn == 1:
                previous = [(prev_m, c, 0) for prev_m in mouse_moves[m]]
            else:
                previous = [(m, prev_c, 1) for prev_c in cat_moves[c]]
            for state in previous:
                prev_m, prev_c, prev_turn = state
                if state in won or prev_m == prev_c or prev_c == food:
                    continue
                if prev_turn == 1:
                    cat_options_left[prev_m, prev_c] -= 1
                    if cat_options_left[prev_m, prev_c]:
                        continue
                won.add(state)
                queue.append(state)

        return (mouse, cat, 0) in won
