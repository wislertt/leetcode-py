class Solution:
    # Time: O(m + n)
    # Space: O(1)
    def min_cost(
        self, start_pos: list[int], home_pos: list[int], row_costs: list[int], col_costs: list[int]
    ) -> int:
        # Costs are non-negative, so enter each row and column between start and home once.
        start_row, start_col = start_pos
        home_row, home_col = home_pos
        row_step = 1 if home_row >= start_row else -1
        col_step = 1 if home_col >= start_col else -1
        rows = range(start_row + row_step, home_row + row_step, row_step)
        cols = range(start_col + col_step, home_col + col_step, col_step)
        return sum(row_costs[r] for r in rows) + sum(col_costs[c] for c in cols)
