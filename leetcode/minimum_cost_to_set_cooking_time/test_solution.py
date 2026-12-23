import pytest

from leetcode_py import logged_test

from .helpers import assert_min_cost_set_time, run_min_cost_set_time
from .solution import Solution


class TestMinimumCostToSetCookingTime:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "start_at, move_cost, push_cost, target_seconds, expected",
        [
            (1, 2, 1, 600, 6),
            (0, 1, 2, 76, 6),
            (0, 1, 1, 1, 2),
            (9, 100000, 100000, 6039, 400000),
            (5, 1, 1, 60, 4),
            (6, 5, 1, 60, 7),
            (0, 1, 1, 99, 3),
            (1, 1, 1, 100, 5),
            (9, 3, 7, 6000, 34),
            (7, 100000, 1, 5999, 300004),
            (2, 1, 100000, 6000, 400003),
            (8, 1, 1, 8, 1),
            (8, 77459, 56127, 3149, 456885),
            (4, 25090, 53978, 2721, 266092),
            (2, 26029, 96060, 4858, 488356),
            (5, 60870, 89618, 2558, 601952),
            (3, 96899, 74591, 1256, 685960),
            (4, 71315, 22013, 5272, 373312),
        ],
    )
    def test_min_cost_set_time(
        self, start_at: int, move_cost: int, push_cost: int, target_seconds: int, expected: int
    ):
        result = run_min_cost_set_time(Solution, start_at, move_cost, push_cost, target_seconds)
        assert_min_cost_set_time(result, expected)
