import pytest

from leetcode_py import logged_test

from .helpers import assert_min_cost_to_move_chips, run_min_cost_to_move_chips
from .solution import Solution


class TestMinimumCostToMoveChipsToTheSamePosition:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "position, expected",
        [
            ([1, 2, 3], 1),
            ([2, 2, 2, 3, 3], 2),
            ([1, 1000000000], 1),
            ([1], 0),
            ([1000000000], 0),
            ([1, 2], 1),
            ([7, 7, 7, 7], 0),
            ([1, 3, 5, 7, 9], 0),
            ([2, 4, 6, 8], 0),
            ([1, 2, 3, 4, 5, 6], 3),
            ([9, 8, 7, 6, 5], 2),
            ([1, 1, 1, 2], 1),
            ([999999999, 1000000000, 1, 2, 3], 2),
            ([3, 3, 1, 2, 6, 8, 10, 4], 3),
            (list(range(1, 101)), 50),
            ([1000000000] * 100, 0),
            ([1000000000] * 51 + [999999999] * 49, 49),
            (list(range(1, 1000000000, 10101009)), 50),
        ],
    )
    def test_min_cost_to_move_chips(self, position: list[int], expected: int):
        result = run_min_cost_to_move_chips(Solution, position)
        assert_min_cost_to_move_chips(result, expected)
