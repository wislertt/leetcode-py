import pytest

from leetcode_py import logged_test

from .helpers import assert_min_cost, run_min_cost
from .solution import Solution


class TestMinimumCostHomecomingOfARobotInAGrid:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "start_pos, home_pos, row_costs, col_costs, expected",
        [
            ([1, 0], [2, 3], [5, 4, 3], [8, 2, 6, 7], 18),
            ([0, 0], [0, 0], [5], [26], 0),
            ([0, 0], [0, 1], [1], [2, 3], 3),
            ([0, 1], [0, 0], [1], [2, 3], 2),
            ([0, 0], [1, 0], [4, 9], [7], 9),
            ([1, 0], [0, 0], [4, 9], [7], 4),
            ([2, 2], [0, 0], [1, 2, 3], [4, 5, 6], 12),
            ([0, 2], [2, 0], [3, 3, 3], [3, 3, 3], 12),
            ([0, 0], [2, 2], [0, 0, 0], [0, 0, 0], 0),
            ([0, 0], [0, 2], [10000, 0, 10000], [1, 10000, 10000], 20000),
            ([2, 0], [2, 2], [4, 14, 11], [17, 2, 7], 9),
            ([0, 1], [1, 1], [12, 11], [0, 18], 11),
            ([0, 0], [2, 1], [17, 20, 11, 20, 1], [17, 4], 35),
            ([0, 0], [1, 0], [6, 18, 13], [20, 1, 10, 12], 18),
            ([1, 2], [3, 2], [12, 20, 14, 8], [7, 11, 8], 22),
            ([1, 0], [3, 3], [11, 9, 6, 10], [6, 16, 0, 19, 19], 51),
            ([1, 2], [0, 0], [6, 6, 19, 8, 9], [5, 20, 2], 31),
            ([1, 0], [1, 2], [8, 10], [17, 15, 7, 12], 22),
        ],
    )
    def test_min_cost(
        self,
        start_pos: list[int],
        home_pos: list[int],
        row_costs: list[int],
        col_costs: list[int],
        expected: int,
    ):
        result = run_min_cost(Solution, start_pos, home_pos, row_costs, col_costs)
        assert_min_cost(result, expected)

    @pytest.mark.parametrize(
        "start_pos, home_pos, row_costs, col_costs, expected",
        [
            ([0, 0], [99999, 99999], [10000] * 100000, [10000] * 100000, 1999980000),
            ([99999, 99999], [0, 0], [10000] * 100000, [0] * 100000, 999990000),
            ([50000, 50000], [50000, 50000], [10000] * 100000, [10000] * 100000, 0),
        ],
    )
    def test_min_cost_near_limits(
        self,
        start_pos: list[int],
        home_pos: list[int],
        row_costs: list[int],
        col_costs: list[int],
        expected: int,
    ):
        result = run_min_cost(Solution, start_pos, home_pos, row_costs, col_costs)
        assert_min_cost(result, expected)
